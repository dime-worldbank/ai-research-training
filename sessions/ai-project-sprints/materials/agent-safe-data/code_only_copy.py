#!/usr/bin/env python3
"""
Code-only copy of a project whose data lives INSIDE the project folder.

Give the AI agent the COPY, not the original project. Run this on YOUR OWN machine:

    python code_only_copy.py <project_folder> <new_folder>
    python code_only_copy.py <project_folder> <new_folder> --skip-dir DataWork

The copy has your code and documents, and data_inventory.csv: one row per data
file it left out, with its path, size, hash, Excel sheet names and VARIABLE
NAMES. Never values, value labels or variable labels. So the agent knows which
datasets exist and what is in them, and writes code that runs on the real data
when YOU run it from the original project.

Data already outside the project (e.g. code on GitHub, data on OneDrive)?
You don't need this script: run data_inventory.do / .R / .py (in this
folder, from the World Bank reproducibility skill) and save data_inventory.csv
in your repo.
The columns here match that inventory.

What is left out of the copy:
  - data files: .dta .csv .tsv .xlsx .xls .sav .rds .RData .rda .parquet .feather
    .json .shp (and shapefile parts) .zip .gz .7z .sas7bdat .pkl .h5 .db .sqlite ...
  - logs and console output: .log .smcl .Rout .Rhistory
  - .git and hidden files and folders
  - any folder you name with --skip-dir, at any depth
Jupyter notebooks are copied with their cell outputs removed.

Variable names are read from file headers only:
  .dta (Stata 8 and later), .csv, .tsv  -> standard library, nothing to install
  .xlsx -> openpyxl    .sav -> pyreadstat    .parquet -> pyarrow    .xls -> pandas + xlrd
If a package is missing, that file is still listed, without variable names.
Use --no-varnames if the names themselves are sensitive, --no-hash to go faster.

Not watertight: a .txt or .md file can still contain data, and output tables can
contain unpublished results. Look through the copied files and open
data_inventory.csv before you give the copy to the agent.

Standard library only (Python 3.8+); the packages above are optional.
"""
import argparse
import csv
import datetime
import hashlib
import json
import shutil
import struct
import sys
from pathlib import Path

DATA_EXT = {
    ".dta", ".csv", ".tsv", ".xlsx", ".xls", ".xlsm", ".sav", ".por", ".sas7bdat",
    ".rds", ".rdata", ".rda", ".parquet", ".feather", ".json", ".geojson",
    ".shp", ".shx", ".dbf", ".prj", ".cpg", ".gpkg", ".kml", ".tif", ".tiff",
    ".zip", ".gz", ".7z", ".tar", ".rar",
    ".pkl", ".pickle", ".h5", ".hdf5", ".db", ".sqlite", ".mat", ".npy", ".npz",
}
LOG_EXT = {".log", ".smcl", ".rout", ".rhistory"}

INVENTORY_FIELDS = [
    "filename", "path", "sha256sum", "date", "modified", "extension", "size_bytes",
    "n_vars", "sheets", "variables",
    # to fill in by the author (external inputs only)
    "source", "url", "access_date", "license", "availability", "notes",
    # to fill in by the author for EVERY file
    "contains_pii",
]

missing_packages = set()


# ------------------------------------------------------------------
# Variable names, from file headers only
# ------------------------------------------------------------------
def dta_varnames(path):
    """Variable names of a Stata .dta file (formats 113-119), header only."""
    with open(path, "rb") as fh:
        start = fh.read(11)
        if start == b"<stata_dta>":
            # Stata 13 and later (formats 117, 118, 119): tagged header
            buf = start
            while b"</varnames>" not in buf:
                block = fh.read(1 << 20)
                if not block or len(buf) > (256 << 20):
                    raise ValueError("varnames not found")
                buf += block
            release = int(buf[buf.index(b"<release>") + 9: buf.index(b"</release>")])
            width = 33 if release == 117 else 129
            raw = buf[buf.index(b"<varnames>") + 10: buf.index(b"</varnames>")]
            names = [raw[i:i + width] for i in range(0, len(raw), width)]
        else:
            # Stata 8 to 12 (formats 113, 114, 115): fixed binary header
            release, byteorder = start[0], start[1]
            if release not in (113, 114, 115):
                raise ValueError(f"unsupported .dta format {release}")
            endian = ">" if byteorder == 1 else "<"
            nvar = struct.unpack(endian + "H", start[4:6])[0]
            fh.seek(4 + 2 + 4 + 81 + 18 + nvar)  # header, data label, timestamp, type list
            raw = fh.read(nvar * 33)
            names = [raw[i:i + 33] for i in range(0, len(raw), 33)]
    out = []
    for n in names:
        n = n.split(b"\0", 1)[0]
        try:
            out.append(n.decode("utf-8"))
        except UnicodeDecodeError:
            out.append(n.decode("latin-1"))  # older Stata files
    return out


def describe_file(path, ext):
    """Return (variable names or None, sheet names). Never reads values."""
    sheets = []
    try:
        if ext == "dta":
            return dta_varnames(path), sheets
        if ext in ("csv", "tsv"):
            with open(path, newline="", encoding="utf-8-sig", errors="replace") as fh:
                return next(csv.reader(fh, delimiter="\t" if ext == "tsv" else ","), []), sheets
        if ext in ("xlsx", "xlsm"):
            import openpyxl
            wb = openpyxl.load_workbook(path, read_only=True)
            sheets = wb.sheetnames
            first_row = next(wb[sheets[0]].iter_rows(max_row=1, values_only=True), ())
            wb.close()
            return [str(c) for c in first_row if c is not None], sheets
        if ext == "sav":
            import pyreadstat
            _, meta = pyreadstat.read_sav(str(path), metadataonly=True)
            return list(meta.column_names), sheets
        if ext == "parquet":
            import pyarrow.parquet as pq
            return list(pq.read_schema(path).names), sheets
        if ext == "xls":
            import pandas as pd
            xls = pd.ExcelFile(path)
            sheets = xls.sheet_names
            return list(xls.parse(sheets[0], nrows=0).columns), sheets
    except ImportError as err:
        missing_packages.add(err.name or str(err))
    except Exception:
        pass
    return None, sheets


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def inventory_row(f, shown_path, varnames, do_hash, today):
    ext = f.suffix.lower().lstrip(".")
    variables, sheets = describe_file(f, ext) if varnames else (None, [])
    st = f.stat()
    row = dict.fromkeys(INVENTORY_FIELDS, "")
    row.update({
        "filename": f.name,
        "path": shown_path,
        "sha256sum": sha256(f) if do_hash else "",
        "date": today,
        "modified": datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
        "extension": ext,
        "size_bytes": st.st_size,
        "n_vars": "" if variables is None else len(variables),
        "sheets": " | ".join(sheets),
        "variables": " ".join(variables or []),
    })
    return row


# ------------------------------------------------------------------
# Code-only copy
# ------------------------------------------------------------------
def strip_notebook(src: Path, dst: Path) -> bool:
    try:
        nb = json.loads(src.read_text(encoding="utf-8"))
        for cell in nb.get("cells", []):
            if cell.get("cell_type") == "code":
                cell["outputs"] = []
                cell["execution_count"] = None
        dst.write_text(json.dumps(nb, indent=1), encoding="utf-8")
        return True
    except (ValueError, OSError):
        return False


def is_hidden(rel: Path) -> bool:
    return any(part.startswith(".") for part in rel.parts)


def main() -> int:
    p = argparse.ArgumentParser(
        description="Code-only copy of a project, with data_inventory.csv (variable names, no values).")
    p.add_argument("project", type=Path, help="your project folder")
    p.add_argument("dest", type=Path, help="new folder for the code-only copy (outside the project)")
    p.add_argument("--skip-dir", action="append", default=[],
                   help="folder name to leave out of the copy (repeatable), e.g. DataWork")
    p.add_argument("--no-varnames", action="store_true", help="do not list variable names")
    p.add_argument("--no-hash", action="store_true", help="do not compute SHA-256 hashes")
    a = p.parse_args()

    src = a.project.resolve()
    if not src.is_dir():
        sys.exit(f"Not a folder: {src}")
    dst = a.dest.resolve()
    if dst == src or src in dst.parents:
        sys.exit("The new folder must be OUTSIDE the project folder.")
    if dst.exists() and any(dst.iterdir()):
        sys.exit(f"{dst} already exists and is not empty. Pick a new folder.")

    skip_dirs = {d.lower() for d in a.skip_dir}
    today = datetime.date.today().isoformat()
    copied, skipped, failed_nb, inventory = [], [], [], []

    # 1. Walk the project: copy code, list data
    for f in sorted(src.rglob("*")):
        rel = f.relative_to(src)
        if is_hidden(rel) or not f.is_file() or f.name == "data_inventory.csv":
            continue
        ext = f.suffix.lower()
        if ext in DATA_EXT:
            inventory.append(inventory_row(f, rel.as_posix(), not a.no_varnames, not a.no_hash, today))
            skipped.append(rel)
            continue
        if ext in LOG_EXT or any(part.lower() in skip_dirs for part in rel.parts):
            skipped.append(rel)
            continue
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        if ext == ".ipynb":
            if not strip_notebook(f, out):
                failed_nb.append(rel)
                continue
        else:
            shutil.copy2(f, out)
        copied.append(rel)

    # 2. Write the inventory into the copy
    dst.mkdir(parents=True, exist_ok=True)
    inv_path = dst / "data_inventory.csv"
    with inv_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=INVENTORY_FIELDS)
        w.writeheader()
        w.writerows(inventory)

    # 3. Report
    print(f"Code-only copy written to: {dst}\n")
    print(f"Copied {len(copied)} files:")
    for r in copied:
        print(f"  + {r}")
    print(f"\nLeft out {len(skipped)} files (data, logs and --skip-dir folders).")
    if failed_nb:
        print("\nNotebooks NOT copied (could not strip outputs):")
        for r in failed_nb:
            print(f"  ! {r}")
    with_vars = sum(1 for r in inventory if r["n_vars"] != "")
    print(f"\nData inventory: {inv_path}")
    print(f"  {len(inventory)} data files listed, {with_vars} with variable names. No values.")
    if missing_packages:
        print("  Variable names skipped for some files. To include them, install: "
              + ", ".join(sorted(missing_packages)))
    print("\nCheck the copied files and data_inventory.csv before giving the copy to an AI agent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
