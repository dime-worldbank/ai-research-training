# Sprint planning worksheet

Answer these questions **before** you open the agent. Write short answers: a few words or a line each is enough. Only you know these answers; the agent will turn them into a plan.

Download this file, fill it in, and save it in your project folder (for example as `docs/sprint-plan.md`). See a [filled-in example](https://github.com/dime-worldbank/ai-research-training/blob/main/sessions/ai-project-sprints/materials/planning-worksheet/example.md). Leave the box below as it is: it tells the agent how to use your answers.

---

> **For the AI agent reading this file**
>
> A researcher filled in this worksheet to plan a task for a one-day AI sprint. The answers are under each question, after the `>` marks. Use it to **plan, not to build**:
>
> - **Don't write code or create files yet.** Propose a plan and wait for approval.
> - **Check readiness first.** If section 2 shows the project isn't ready to work with an agent (data mixed with code, confidential data not separated, no main script, documents not saved in the project), make reorganizing **step 0** of the plan and say what to change before the task itself.
> - **Use only what the worksheet and the files it names say.** If something is missing or unclear, ask. Don't guess, and mark anything you had to assume.
> - **Never open, read or print data files** (`.dta`, `.csv`, `.xlsx`, `.rds`, `.parquet`…) or folders the worksheet marks as confidential. Use `data_inventory.csv`, the questionnaires and the codebook for the data's structure.
> - **The researcher makes the research decisions** (sample, definitions, cleaning rules, specifications). List them as questions; don't settle them yourself.
> - **Reuse before you build.** If section 3 names an existing skill, plan around it.
> - **Address the roadblocks in section 7.** Say which ones you can help with and which the researcher has to resolve (access, licenses, approvals, a colleague's input).
> - **Keep it small.** Aim for the "smallest version" in section 1, in steps that each fit one session.
>
> Your plan should cover: (1) step 0, if the project needs reorganizing; (2) a draft memory file for the project (`CLAUDE.md` or `.github/copilot-instructions.md`); (3) the steps, each tagged as a prompt, script, memory file or skill; (4) the decisions the researcher must make; (5) the roadblocks and how to get around them; (6) what's missing from the worksheet.

---

## 1. The task

**What do you want to automate or speed up?** (one sentence)

>

**What is the smallest version you could finish today?**

>

## 2. Where are you now?

**What is the project about?** (2–3 lines: research question, design, country)

>

**What stage is the project at?** (design · data collection · cleaning · construction · analysis · writing · several rounds at different stages)

>

**Is the project ready to work with an agent?** Tick what's already true:

- [ ] Code and data are in separate folders (or you can make a [code-only copy](https://github.com/dime-worldbank/ai-research-training/blob/main/sessions/ai-project-sprints/README.md#keep-the-data-away-from-the-agent))
- [ ] Confidential data (PII) is kept apart from de-identified data
- [ ] There is a main script, or at least a clear order to run the scripts in
- [ ] Key documents (questionnaires, PAP, table shells) are saved as files in the project, not only in email or on paper
- [ ] The code is in Git
- [ ] You have a `data_inventory.csv` (made with one of the [agent-safe-data scripts](https://github.com/dime-worldbank/ai-research-training/tree/main/sessions/ai-project-sprints/materials/agent-safe-data))

**Do you need to reorganize before the agent can help?** If you left boxes empty, say which. Reorganizing may be today's task, and the agent can help with that too.

>

## 3. Inputs: what already exists?

**Is there already a skill for this?** Check the [DIME skills library](https://github.com/dime-worldbank/coding-agents-hub/tree/main/skills-library) (the [README](https://github.com/dime-worldbank/coding-agents-hub/blob/main/skills-library/README.md) lists them all, with install steps). Name any you'll use, or write "none found".

>

**Documents** (questionnaires, PAP, concept note, table shells, codebook, a previous report…): name them and where they live.

>

**Code** (existing scripts, a main file, folder structure):

>

**Data** (which datasets, which folders). Attach `data_inventory.csv`; never the data itself.

>

**What's missing that you would need?**

>

## 4. Outputs: what should exist at the end?

**Which files?** (scripts, datasets, tables, charts, a memory file…)

>

**Where do they go?** (folder paths)

>

## 5. Data and tools

**Is any of the data or documents confidential?** (PII, unpublished results, restricted under a data agreement)

>

**Does the agent need to see the data, or only its structure?** (variable names, inventory, codebook)

>

**Which tool will you use, given the answers above?** (GitHub Copilot / Claude Code Enterprise / code only). Play the "Which tool for my task?" slide if unsure.

>

## 6. Decisions only you can make

**Which choices need your judgment?** (e.g. sample, variable definitions, cleaning rules, outliers, specifications). List them so the agent asks you instead of guessing.

>

## 7. Roadblocks

**What could stop you, today or later?** For example: no access to the data or the tool yet, a data agreement that doesn't allow this use, documents that only exist on paper, a PAP that's unclear or missing, code someone else wrote that you don't understand, waiting on a colleague.

>

## 8. Checking

**How will you know the result is right?**

>

**What would a mistake look like?**

>

## 9. Will you do this again?

**On new data? In other survey rounds? On other projects?**

>

> One-off → a **prompt**. Same project, many sessions → a **memory file**. Rerun on new data → a **script**. Same procedure across projects → a **skill**.

---

## Next: give it to the agent

Open your project in the agent, switch to **plan mode**, and paste:

```text
Here is my sprint planning worksheet: @docs/sprint-plan.md
and my data inventory: @data_inventory.csv

Follow the instructions in the box at the top of the worksheet and propose a plan.
```

Then review the plan: correct it, answer the decisions, and save the memory file. That memory file is what you take into Hands-on 2.
