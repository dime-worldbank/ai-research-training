---
layout: default
title: "Demo project: lessons from project evaluations"
---

[← Back to the session page](../)

# Demo project: lessons from project evaluations

The example used in the session. The task: read the "lessons" section of a
World Bank project evaluation and turn it into a table of single lessons, each
with a direction (what to emulate, what to avoid), a word-for-word quote and a
theme.

| Download | What's inside |
|---|---|
| [icr-lessons.zip](https://github.com/dime-worldbank/ai-research-training/raw/refs/heads/main/sessions/ai-enabled-workflows/materials/icr-lessons.zip) | 48 lessons texts, two of them coded by hand, the list of themes, the helper skill `agent-workflow-builder`, and the harness at three stages |
| [agent-workflow-builder](https://github.com/dime-worldbank/coding-agents-hub/tree/main/skills-library/ai-skill-building/agent-workflow-builder) | The helper skill on its own, in our skills library: converting office files, looking back at earlier sessions, check scripts, review sheet, writing down a chat as a skill, test set, testing cheaper models. For any repeated task |
| [your-own-workflow.md](your-own-workflow.md) | The same steps and prompts for a task of your own |

## The data

The texts are the lessons sections of 48 Implementation Completion Report
Reviews (ICRRs) written by the Independent Evaluation Group (IEG), from fiscal
years 2012 to 2025, twelve from each of four practice groups. Each is between
900 and 2,500 characters long. They are public and contain no confidential data.

They are a sample from IEG's open dataset *World Bank Project Lessons*
(CC BY 4.0), as prepared in:

> Agapitova, N., Nedayvoda, A., Winkler, S., de Rothschild, A., Ertekin, E. and
> Lenoble, S. (2026). *Reproducibility package for "Innovation Patterns in the
> World Bank Group Portfolio"*. World Bank.
> <https://doi.org/10.60572/f3ma-2q12>

We use the package only as a source of clean, public texts. Its authors study
innovation patterns in the Bank's portfolio, which is a different question
from the task here.

The full dataset has lessons from more than 7,500 project evaluations completed
between 1998 and 2025. `make_sample.R` in this folder shows how the 48 were drawn.

## What is in the folder

```text
icr-lessons/
├── data/
│   ├── texts/              48 lessons texts, one file each (T01947.txt, ...)
│   └── projects.csv        project, country, region, practice group, year
├── themes.md               the seven themes and what each covers
├── by-hand/
│   └── hand_coded.csv      two texts coded by hand: the standard to match
├── .agents/skills/
│   └── agent-workflow-builder/   helper skill: review sheet, capture, test set
├── harness/
│   ├── 1-check-scripts/    the check script, the review sheet script, the themes as a table
│   ├── 2-first-skill/      memory file and skill after the first round of corrections
│   └── 3-refined/          the same after testing on new texts, with a test set
└── example-output/         what a run produces: lessons, review sheet, theme counts, summary
```

The project starts without a skill for the task. Building one is the exercise.
The one skill that is already installed, `agent-workflow-builder`, is a general
helper for the steps below and knows nothing about lessons. The
`harness/` folders are there if you want to skip ahead or compare: copy the
contents of a stage into the top of the project folder.

## Set up

1. Download [icr-lessons.zip](https://github.com/dime-worldbank/ai-research-training/raw/refs/heads/main/sessions/ai-enabled-workflows/materials/icr-lessons.zip) and unzip it.
2. Open the `icr-lessons/` folder in VS Code (**File → Open Folder**).
3. Open the Copilot Chat or Claude Code panel and select agent mode.

The scripts are written in R and need no packages. Without R you can still
code lessons; the agent cannot then run the checks or build the review sheet.

## The steps and their prompts

Each piece is added when a problem calls for it. Stay in one chat for steps 2
and 3.

### 1. By hand

Open `data/texts/T05744.txt` and `by-hand/hand_coded.csv` side by side. The
second file shows how the first was coded: one row per lesson, one sentence
each, a direction, a quote copied from the text, a theme from `themes.md`.

### 2. Experiment

**A first ask.** No examples yet:

```text
The files in data/texts/ are the lessons sections of World Bank project
evaluations. Pull out the lessons from T04432, T03770, T05115, T04973 and
T03181, sort them into my themes (themes.md) and save a table as
output/lessons.csv.
```

**Show it what you did.**

```text
Not quite. I code these by hand: see by-hand/hand_coded.csv for two texts I
did. Use the same columns and do the five texts again the same way.
```

**Correct it in plain words.** Read the result against the texts. Corrections
that came up when we prepared the session:

```text
Each lesson is one sentence of at most 30 words. Keep the general lesson and
leave out what happened in this project.
```

```text
Stay within the text. Add nothing the text does not say, and keep the strength
of the claim: "could have strengthened" is not "strengthens".
```

```text
Sentences about what happened in this project are not lessons of their own.
```

```text
When the text says what went wrong, that is its own row with direction Avoid.
```

```text
You decided several unclear cases on your own and told me afterwards. Next
time list them as open questions and wait for my answer.
```

**Add a check.** The problem: the agent says the quotes are in the text, and
you cannot verify a hundred quotes by eye.

```text
/agent-workflow-builder I want a script that checks that every quote in
output/lessons.csv is really in its source text, and the length limits.
```

The agent first tells you what it will check and what counts as a problem,
with a recommendation, and waits. Here the decision is about spacing: the
texts have missing spaces, so compare letters and digits only.

Without the helper skill:

```text
Write a script, scripts/check_lessons.R, that checks every row of
output/lessons.csv: the quote is found in its source text, the lesson is one
sentence of at most 30 words, the direction is Emulate or Avoid, the theme is
one of mine. The texts have missing spaces, so compare letters and digits
only. Run it and show me what it finds.
```

**Add a view.** The problem: checking means switching between the table and
five text files.

```text
/agent-workflow-builder build me a review sheet for output/lessons.csv
```

The agent writes a short script that feeds a ready-made page. Open
`output/review.html` in a browser, write notes under the lessons that should
change, tick the texts that are right, select **Copy my notes** and paste them
into the chat.

Without the helper skill, this prompt gets you a similar page:

```text
Write a script that builds output/review.html: each text next to its lessons,
with the quote of each lesson highlighted in the text, a field under each
lesson for my note, and a button that copies all my notes.
```

**Add a codebook.** The problem: you keep answering the same question about
where one theme ends.

```text
Turn themes.md into a table, references/themes.csv, with a column
boundary_rule. Write down what I decided so far: assessing an agency's
capacity goes to theme 2 even during preparation; financial management,
procurement, audit and anti-corruption go to theme 2; the Bank's own staff
and supervision go to theme 3. Make the check and the review sheet read it.
```

To skip the two scripts, copy the contents of `harness/1-check-scripts/` into
the top of the project folder.

### 3. Write it down

```text
/agent-workflow-builder write down what we built, so that a new chat gets
this right the first time
```

The agent goes back through the chat, lists your examples, corrections, checks
and decisions with the place each will go, marks what it inferred, and asks
what is missing. Strike what you did not mean and answer its questions. Only
then does it write the skill and the memory file.

Without the helper skill:

```text
Turn what we built in this chat into a skill, so that a new chat gets this
right the first time. First list what you will write down and ask me what is
missing.
- Put the procedure and my rules in .agents/skills/icr-lessons/SKILL.md.
- Move the scripts and the codebook into the skill folder.
- Put facts about this project and its data in AGENTS.md.
- Keep my two hand-coded texts and the rows I corrected as examples.
- Stop for my review after the review sheet is built.
Show me the files before you finish.
```

Read what it wrote. Remove what you did not say, and correct what it
understood differently.

To skip this step, copy the contents of `harness/2-first-skill/` (the file
`AGENTS.md` and the folder `.agents/`) into the top of the project folder.

### 4. Run and check

Open a **new chat**. In VS Code with Copilot, type `/` and choose the skill:

```text
/icr-lessons code the next ten texts
```

If the skill is not listed, or in Claude Code, this works everywhere:

```text
Read .agents/skills/icr-lessons/SKILL.md and code the next ten texts.
```

Approve the `Rscript` commands when your tool asks. When the agent stops, open
`output/review.html` and review as before.

### 5. Repeat

Notes that came up when we prepared the session:

```text
T03108: the text says three key lessons and there are five rows. The Avoid
rows repeat the Emulate rows from the other side. One passage is one row.
```

```text
T03455-L01: capacity building of communities is theme 4 only. Theme 2 is
for agencies.
```

Then ask for the rules behind the notes:

```text
Which of my notes are general rules and not one-off fixes? Propose the exact
changes to the skill and the codebook, and wait for my approval.
```

To skip to the refined version, copy the contents of `harness/3-refined/`
into the top of the project folder, replacing the earlier files.

### 6. Test a change

The refined skill keeps the lessons you have approved, for texts that are not
used as examples, in `evals/reviewed.csv`. After changing the skill, in a new
chat:

```text
/icr-lessons I changed the skill. Test the change against the reviewed texts.
```

The agent codes those texts again without looking at the approved rows, a
script reports what came out differently, and the review sheet marks each
lesson as same, changed, new or missing.

### 7. Summarize

```text
/icr-lessons summarize the lessons coded so far
```

## Notes for presenting

- **Short version of the deck.** Add `?short` to the address of the slides
  (`.../slides/?short`) to present without the slides marked as full-only in
  the source (`{.full-only}` after the slide title). The full deck, without
  `?short`, keeps every slide and is the one to read afterwards. To move a
  slide in or out of the short version, add or remove that mark and render.

- **Choice of model.** With a large model the first attempts are already close
  and there is less to correct. For steps 2 and 3, a small, fast model in the
  model picker makes the gaps easier to see. In preparation, a small model
  returned 34 lessons from five texts where a careful reader counts about 25,
  and added a recommendation one text did not make.
- **Texts with the most traps.** `T04973` (mentions 17 lessons, reproduces
  six), `T03455` (lessons run together with their supporting sentences),
  `T03108` (announces three lessons, states each from two sides), `T03940`
  (lessons as a numbered list inside one paragraph).
- **What was tested.** The prompts and the three stages were run with Claude
  models. Run them once in the tool and model you will present with.

## A note on scale

Forty-eight texts fit in a chat. The full dataset is a job for a script that
calls a model once per batch of texts. The skill is still where the rules are
developed and tested: the script uses the same rules, codebook, examples and
checks.
