# Sprint planning worksheet: example

A filled-in [worksheet](./worksheet.md) for a made-up project. The task is "an agent that constructs variables and runs the analysis from the PAP, with tables and charts". The project is **not quite ready** for an agent, which is common, so the plan starts with a step 0. Your answers can be shorter than these.

---

## 1. The task

**What do you want to automate or speed up?**

> Construct the PAP's outcome variables and produce the main results tables and charts from the endline data.

**What is the smallest version you could finish today?**

> The construction script for the **primary outcomes** (PAP section 4.1) and **Table 2** (ITT on primary outcomes). Secondary outcomes and heterogeneity come later.

## 2. Where are you now?

**What is the project about?**

> Cluster RCT of a farmer extension program: 120 villages, 60 treated, about 2,400 households. Does training plus SMS reminders raise adoption of improved seeds and maize yields?

**What stage is the project at?**

> Endline data collection finished last month. Baseline and endline are cleaned; construction and analysis haven't started.

**Is the project ready to work with an agent?**

- [ ] Code and data are in separate folders
- [x] Confidential data (PII) is kept apart from de-identified data
- [x] There is a main script
- [ ] Key documents are saved as files in the project
- [ ] The code is in Git
- [ ] You have a `data_inventory.csv`

**Do you need to reorganize before the agent can help?**

> Yes. Everything (code, data, outputs) is in one `DataWork/` folder on OneDrive, so I can't open it in the agent as it is. PII is already in its own `Encrypted/` folder. The table shells are only in an email from my PI. No Git, no inventory.

## 3. Inputs: what already exists?

**Is there already a skill for this?**

> From the [skills library](https://github.com/dime-worldbank/coding-agents-hub/tree/main/skills-library):
> - [stata-skill](https://github.com/dylantmoore/stata-skill): installed, for Stata conventions
> - [reproduce-manual-exhibit](https://github.com/dime-worldbank/ai-research-training/tree/main/bootcamp/sessions/day-2/reproducible-exhibits/skills/reproduce-manual-exhibit): to turn my Word table shells into code
> - [research-code-review](https://github.com/dime-worldbank/coding-agents-hub/tree/main/skills-library/ai-review-code/research-code-review): to check the scripts at the end
> - Nothing for PAP-based variable construction. [EconAgentSkills](https://github.com/JonasWeinert/EconAgentSkills) mentions analysis; I'll look at it after today.

**Documents**

> - PAP (registered, PDF): `docs/PAP.pdf`. Section 4 lists the outcomes, section 5 the specifications
> - Endline questionnaire: `docs/questionnaires/endline.pdf`
> - Table shells (Word): in an email, need to save as `docs/table_shells.docx`

**Code**

> - `main.do` runs the baseline and endline cleaning
> - `DataWork/Endline/Dofiles/` has `import.do` and `clean.do`
> - No construction or analysis code yet

**Data**

> - `endline_clean.dta` and `baseline_clean.dta` (de-identified), in `DataWork/Endline/DataSets/` and `DataWork/Baseline/DataSets/`
> - `data_inventory.csv`: will come from `code_only_copy.py` (step 0)

**What's missing that you would need?**

> The PAP doesn't say how to winsorize yields. I need to decide (probably 99th percentile, by district).

## 4. Outputs: what should exist at the end?

**Which files?**

> - `construct.do`: builds the primary outcomes, each with a comment citing its PAP section
> - `analysis_table2.do`: ITT regressions
> - `table2.tex` and one coefficient plot (`fig_primary.png`)
> - A memory file for the project

**Where do they go?**

> Scripts in `DataWork/Endline/Dofiles/`, outputs in `Outputs/Tables/` and `Outputs/Figures/`, memory file at the project root.

## 5. Data and tools

**Is any of the data or documents confidential?**

> The analysis data is de-identified; PII stays in `Encrypted/`, which the agent never sees. The **results are unpublished**, so the tables and figures count as confidential until the paper is out.

**Does the agent need to see the data, or only its structure?**

> Only the structure: the inventory, the questionnaire and the PAP. I run the code myself on OneDrive.

**Which tool will you use?**

> GitHub Copilot, on a code-only copy (code + inventory, no data). I won't paste the output tables back into Copilot; if I want help reading them, I'll use Claude Code Enterprise.

## 6. Decisions only you can make

> - Sample: drop households that moved between baseline and endline?
> - Yield: winsorize at the 99th percentile, by district (not in the PAP, so I'll flag it as a deviation)
> - Controls: strata fixed effects plus the baseline value of the outcome (PAP 5.2)
> - Standard errors: clustered at the village level
> - Adoption index: equally weighted or Anderson (PAP says Anderson)

## 7. Roadblocks

> - Code and data are mixed, so the agent can't safely open the project (step 0 fixes this for today; moving the code to GitHub is a longer fix)
> - The table shells are only in email
> - Yield units: some farmers answered in bags, and I don't have the bag-to-kg conversion yet (waiting on the field coordinator)
> - I'm not sure the PAP's adoption index definition matches the endline questions; I need to check with my PI

## 8. Checking

**How will you know the result is right?**

> - The treatment/control counts match the randomization file (60/60 villages)
> - The control means in Table 2 are close to what the field team reported
> - Each constructed variable has a range check (`assert`) and I'll tabulate a few by hand

**What would a mistake look like?**

> The wrong sample size after a merge, yields in the wrong unit (kg vs. bags), adoption coded 1 for missing values, or standard errors that aren't clustered.

## 9. Will you do this again?

> Yes: midline tables use the same outcomes, and the next project has a similar PAP.
> → **Memory file** for this project, **scripts** for construction and analysis. If the table formatting works well, turn it into a **skill** later.

---

## What the agent proposed (summary)

After pasting this worksheet with the planning prompt in plan mode, the agent proposed:

0. **Step 0, reorganize (me, ~15 min):** save the table shells to `docs/`, run `code_only_copy.py` on `DataWork/` with `--skip-dir Encrypted`, check the copy and its `data_inventory.csv`, and open the copy in VS Code. Later: put the code in Git and move the data out of the project.
1. **Memory file** (`.github/copilot-instructions.md`): project summary, rounds and their status, folder map, IDs (`hhid`, `village_id`), "never open `Encrypted/`", and pointers to the PAP and questionnaire.
2. **Session 1:** `construct.do` for the PAP 4.1 outcomes. It listed each variable with its question number and left a placeholder for the bag-to-kg conversion.
3. **Session 2:** `analysis_table2.do`, following the table shell. It asked me to confirm the clustering and controls.
4. **Decisions** it added: how to handle "don't know" (-99) codes in the seed questions; whether attrition goes in Table 2 or an appendix.
5. **Roadblocks:** it can't resolve the unit conversion or the PAP question, so it suggested building everything else first and emailing the field coordinator and my PI today.

I did step 0, corrected the folder paths, answered the decisions, and saved the memory file. Hands-on 2 started from Session 1.
