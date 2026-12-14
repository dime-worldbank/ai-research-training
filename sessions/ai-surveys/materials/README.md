# Demo project

A small practice project for the `xlsform-paper-sync` skill. It uses a real survey form from the World Bank Microdata Library, so there are no respondent data. The task is to move between a paper questionnaire and an XLSForm, and to find where the two stop matching.

| Project | What's inside | What it does |
|---|---|---|
| [fansep-demo.zip](fansep-demo.zip) | `00-original/` (the full original form), `01-demo-form/` (the two modules as one XLSForm), three exercise folders, `facilitator-notes/` (answer key and guide), `SOURCE.md` | Two modules (household roster and farmer group membership) from the Nepal Food and Nutrition Security Enhancement Project baseline survey, 2021, collected with SurveyCTO. You make a paper questionnaire from the form, build a form from paper, and find planted differences |

## The three exercises

| Exercise | Folder | You start with | You end with |
|---|---|---|---|
| A. Form to paper | `02-exercise-A-form-to-paper/` | The XLSForm | A paper questionnaire |
| B. Paper to form | `03-exercise-B-paper-to-form/` | A paper questionnaire | A new XLSForm, compared with the original |
| C. Find the differences | `04-exercise-C-find-the-differences/` | A paper questionnaire and a form that do not quite match | A list of the differences |

Each exercise folder has its own `instructions.md` and a `prompt.txt` to start from.

## Set up

1. Download the project, [fansep-demo.zip](fansep-demo.zip), unzip it, and save the `fansep-demo` folder on your computer.
2. Get the skills. Download each as a folder:
   - [xlsform-paper-sync](https://github.com/dime-worldbank/coding-agents-hub/tree/main/skills-library/survey-readiness/xlsform-paper-sync)
   - [SurveyCTO skill](https://github.com/surveycto/surveycto-agent-skill) (needed for Exercise B)
3. Inside the `fansep-demo/` folder, move the skill folders into `.agents/skills/`.
4. Open the `fansep-demo/` folder in VS Code.

Keep the whole folder for each skill, not just `SKILL.md`.

## Prompts

**Exercise A: make a paper questionnaire from the form**

```text
Read xlsform-paper-sync/SKILL.md and use it to create a paper questionnaire
from 01-demo-form/fansep_demo_modules.xlsx.
Use the English labels (label:En). Show skip instructions and valid ranges
next to each question. Save it as a Word file in 02-exercise-A-form-to-paper/.
Do not change the original form.
```

**Exercise B: build the form from paper, then compare it with the original**

```text
Read xlsform-paper-sync/SKILL.md and the SurveyCTO skill.
Create an XLSForm from 03-exercise-B-paper-to-form/paper_questionnaire.docx.
Save it in 03-exercise-B-paper-to-form/ as new_form.xlsx.
Do not look at the other files in 01-demo-form/ yet.
```

```text
Now use xlsform-paper-sync to compare new_form.xlsx with
01-demo-form/fansep_demo_modules.xlsx.
List every difference in flow, wording, choice lists, skip logic and constraints.
Say which differences matter and which are probably harmless.
```

**Exercise C: find the differences**

```text
Read xlsform-paper-sync/SKILL.md and use it to compare
04-exercise-C-find-the-differences/paper_questionnaire.docx
with 04-exercise-C-find-the-differences/fansep_demo_modules_with_differences.xlsx.
List every difference in flow, wording, choice lists, skip logic and constraints.
For each one, give the question, what the paper says, what the form says,
and where to fix it in the form (sheet, row, column).
Do not change any files.
```

**Any other skill**

```text
Read [skill-name]/SKILL.md and use it to [what you need] for [your files].
Do not change the original files.
```

## Good to know

- The demo files contain no respondent data, only a questionnaire and form definitions. When the agent asks about private data, you can confirm that.
- You do not need SurveyCTO to run the exercises. To see a form running, upload it to a SurveyCTO test server.
- Work on copies, and do not let the assistant change the original files.
- The labels in the form are in Nepali (the default) and English (`label:En`). The paper versions use the English labels.
- Exercise C has planted differences. Try it first, then check your list against `facilitator-notes/answer_key.md`.
- The original form is not perfect, as real forms never are. If the assistant flags something odd that was not planted, it may be a genuine quirk of the original.
- The skills are drafts. Tell us what works and what breaks.

The survey comes from the World Bank Microdata Library (reference ID NPL_2021_FANSEPIE-BL_v01_M). See `SOURCE.md` inside the project for the citation.
