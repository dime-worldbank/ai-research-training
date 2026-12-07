---
layout: default
title: "AI Project Sprints"
permalink: /sessions/ai-project-sprints/
---

[← Back to the AI Roadmap series](../../)

# AI Project Sprints

A hands-on day to make progress on **your own task** with the AI tools you already have (Claude Code Enterprise or GitHub Copilot), working in small groups with an instructor.

**Main sprint:** Thursday, December 10, 2026 · **Makeup sprint:** Thursday, January 14, 2027

## In this folder

- [`slides/`](./slides/): **[view the opening deck](./slides/)**, *Best Practices for AI Agents in Research*: key concepts (model, agent, memory file, skill), which tool for which data, and cost-effective use. It also has the slides for each group and the cost & efficiency audit.
- [`materials/agent-safe-data/`](./materials/agent-safe-data/): scripts to give the agent the **structure** of your data without the data: `data_inventory.do` / `.R` / `.py` (data outside the project) and `code_only_copy.py` (data inside the project). Each writes a `data_inventory.csv` with dataset and variable names, no values.
- [`materials/planning-worksheet/`](./materials/planning-worksheet/): for Hands-on 1. A [planning worksheet](./materials/planning-worksheet/worksheet.md) to fill in before opening the agent (task, inputs, outputs, data and tools, decisions, checks), the prompt that turns it into a plan in plan mode, and a [filled-in example](./materials/planning-worksheet/example.md).
- this README: session overview

## Agenda

| Time | Session |
|---|---|
| 10:45 – 11:15 | Best practices for AI agents in research |
| 11:15 – 12:00 | Hands-on 1: planning in your group |
| 12:45 – 14:00 | Hands-on 2: building |
| 14:00 – 14:20 | Cost & efficiency audit |
| 14:20 – 15:15 | Reflections · DECDI standards · Next steps |

## Keep the data away from the agent

The agent needs the **structure** of your data (which datasets exist, which variables they have), not the data itself. Both options give it a `data_inventory.csv` with file names and variable names, never values.

**1. Data outside the project** (code on GitHub, data on OneDrive): open only the repo in VS Code, then run [`data_inventory.do`](https://github.com/dime-worldbank/ai-research-training/blob/main/sessions/ai-project-sprints/materials/agent-safe-data/data_inventory.do) (or [`.R`](https://github.com/dime-worldbank/ai-research-training/blob/main/sessions/ai-project-sprints/materials/agent-safe-data/data_inventory.R) / [`.py`](https://github.com/dime-worldbank/ai-research-training/blob/main/sessions/ai-project-sprints/materials/agent-safe-data/data_inventory.py)) from the reproducibility skill, with the data folder set to OneDrive and the output folder set to your repo. Your main script (`main.do`, `main.R` or `main.py`) holds the data path, so the agent's code runs on the real data when you run it. See the [multi-root workspace guide](https://github.com/dime-worldbank/coding-agents-hub/blob/main/guides/multi-root-VSCode-workspace-setup.md).

**2. Data inside the project:** make a code-only copy with [`code_only_copy.py`](https://github.com/dime-worldbank/ai-research-training/blob/main/sessions/ai-project-sprints/materials/agent-safe-data/code_only_copy.py) and give the agent the copy. Python 3.8+, nothing to install.

```bash
python code_only_copy.py <project_folder> <new_folder>
python code_only_copy.py <project_folder> <new_folder> --skip-dir DataWork
```

The copy leaves out data files (`.dta`, `.csv`, `.xlsx`, `.rds`, `.parquet` and more), logs, `.git` and hidden folders, and any folder you name with `--skip-dir`. Jupyter notebooks are copied with their outputs removed. It writes `data_inventory.csv` into the copy, with the same columns as the reproducibility skill's inventory: path, size, hash, Excel sheet names and variable names of every data file it left out. Variable names are read from file headers only (`.dta`, `.csv`, `.tsv` with no extra packages; `.xlsx`, `.sav`, `.parquet` if `openpyxl`, `pyreadstat` or `pyarrow` is installed). Use `--no-varnames` if the names themselves are sensitive.

Run the agent's code in your original project, where the data is. Better long term: move the data out of the project and use option 1.

It is not watertight: a `.txt` or `.md` file can still contain data, and output tables can contain unpublished results. Look through the copied files and `data_inventory.csv` before you give the copy to the agent.

## Instructors

Add your group's materials (examples, templates, starter prompts) to [`materials/`](./materials/) and link them on your group's slide and in this README.

## Go deeper

- [AI Onboarding: Memory Files and Skills](../ai-skills-and-memory-files/)
- [AI Ethics, Governance, and Safe Use at the World Bank](../ai-ethics-governance/)
- [Claude Enterprise at the World Bank](../ai-claude-enterprise/)
- [Using AI Agents Cost Effectively](../ai-cost-efficiency/)
- [AI Skills for Reproducible Research](../ai-skills-reproducibility/)

Questions: [dimeanalytics@worldbank.org](mailto:dimeanalytics@worldbank.org)
