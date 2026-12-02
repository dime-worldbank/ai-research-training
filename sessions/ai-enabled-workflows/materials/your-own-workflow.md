---
layout: default
title: "Turning your own workflow into a skill"
---

[← Back to the session page](../)

# Turning your own workflow into a skill

A one-page guide for doing with your own task what the session did with the
lessons texts. Work in a project folder opened in VS Code, with GitHub Copilot
or Claude Code in agent mode. Keep private, confidential and restricted data
out of the folder.

## A helper skill

[agent-workflow-builder](https://github.com/dime-worldbank/ai-research-training/raw/refs/heads/main/sessions/ai-enabled-workflows/materials/agent-workflow-builder.zip) does five of the steps
below for you, for any task: it reads your earlier sessions for what you
corrected repeatedly, it writes check scripts, it builds a review sheet, it writes down what you
and the agent worked out in a chat as a skill, and it keeps the cases you
approved as a test set. Unzip it into `.agents/skills/` in your project. Each
step below also gives a prompt that works without it.

It also has two functions for before and after: converting Word, PDF or Excel
inputs into text an agent reads well (`/agent-workflow-builder my inputs are
Word files`), and testing whether a cheaper model can run your finished skill
(`/agent-workflow-builder can a cheaper model run this skill?`).

## Pick the task

A good first task:

- you have done it at least three times and expect to do it again;
- you can tell a good result from a bad one by looking at it;
- it has rules a newcomer would get wrong, the kind you would explain to a new research assistant.

## Already did it a few times with an agent?

Then start from your chat history. With the helper skill:

```text
/agent-workflow-builder I have done <task> with you a few times already.
Look back at my earlier sessions on this project.
```

It reads only what you typed in earlier sessions, lists what you asked for and
corrected, most repeated first, and asks you to confirm. In Claude Code the
session logs are on your machine. In VS Code with Copilot, export the chats you
remember (Command Palette, **Chat: Export Chat...**) into a folder in the
project and name that folder. With the confirmed list, go to step 3.

## 1. By hand

Put two or three cases you have already done into the folder: the input and
the result you produced. If you have none, do two now and save them.

While you do them, note every decision you make. These notes are the raw
material for the skill.

## 2. Experiment

Ask the agent to do a few new cases. Start plainly, then show it your examples:

```text
The files in <input folder> are <what they are>. I process them by hand:
see <examples> for cases I did. Do the same for <two or three new cases>
and save the result in output/.
```

Compare the result with what you would have produced. Correct it in the chat,
one point at a time, in plain words:

```text
That is two separate items, split them.
```

```text
Do not round here. Keep the value exactly as it is in the source.
```

Watch how the agent works, not only what it produces: which files it opens,
what it runs, where it hesitates.

Add a piece only when a problem calls for it:

| The problem | Ask for |
|---|---|
| "It says it checked. How do I know?" | `/agent-workflow-builder I want a script that checks ...`, or in your own words: a script that checks it, run after every batch |
| "Checking takes me longer than doing it." | `/agent-workflow-builder build me a review sheet`, or in your own words: the output next to the source, what was used highlighted, a place for your notes |
| "I keep answering the same question." | A reference file (a codebook, a list of cases, a template) that holds each answer once |

## 3. Write it down

When the result is close to what you want, ask the agent to write down what
you built, in the same chat:

```text
/agent-workflow-builder write down what we built, so that a new chat gets
this right the first time
```

It lists what it found in the chat, marks what it inferred, and asks what is
missing before it writes anything. Without the helper skill:

```text
Turn what we built in this chat into a skill, so that a new chat gets this
right the first time.
- Put the procedure and my rules in .agents/skills/<name>/SKILL.md.
- Move the scripts and reference files into the skill folder.
- Put facts about this project and its data in AGENTS.md.
- Keep the cases I corrected as examples the skill can read.
- Add a stop where I review the result before you go on.
Show me the files before you finish.
```

If you already have material for the task (a protocol, a template, a
checklist, comments from past reviews), tell the agent to read it now.

Read what it wrote. Remove anything you did not say, and correct anything it
understood differently from what you meant. Shorter is better: keep a rule
only if the agent got it wrong without it.

**What goes where**

| File | Holds | Example |
|---|---|---|
| `AGENTS.md` (memory file) | Facts about the project that are true for any task in it | "The texts have missing spaces. Leave them as they are." |
| `SKILL.md` | The steps of this task, your rules, and where to stop for approval | "Stop after the review sheet is built and wait for my notes." |
| Reference files | Material the skill looks up: codebook, template, corrected examples | The list of themes and the boundary rules between them |
| Scripts | Every check that can be done by code | "Is each quote found word for word in its source?" |

A stop written in a skill is an instruction, not a lock. For steps that cannot
be undone, also rely on your tool's approval prompt before it runs a command,
and keep the project in Git.

## 4. Run and check

Open a **new chat**, so that the agent knows only what is written down, and
give it cases it has not seen:

```text
/<name> do the next <N> cases
```

If your tool does not list the skill when you type `/`, use
`Read .agents/skills/<name>/SKILL.md and do the next <N> cases.`

Look at the result the way you would check a research assistant's work.

## 5. Repeat

Give your corrections, then ask:

```text
Which of my corrections are general rules and not one-off fixes?
Propose the exact changes to the skill and wait for my approval.
```

Expect some of your own earlier corrections to be wrong or too broad. You see
that only on cases you did not correct by hand.

**Keep a test set.** Set aside the cases you have reviewed and approved, apart
from the examples the skill reads. After each change to the skill, have a new
chat do them again and compare. This tells you whether the change helped and
whether it broke something that was right.

## Which model?

- If you can, build with the strongest model you have: it picks up more from your examples, so you correct less.
- Once the skill and a test set exist, run the test set on cheaper models to see how cheap you can go. Worth it when the task runs regularly.
- Building with a small model from the start costs fewer tokens and more of your time: you have to say more yourself.
- After each test run in a fresh chat, look at what it used. Usage per case times the cases you expect is your running cost.

## When is it good enough?

- A new chat with only the skill gets your test cases right.
- The corrections you still make are about single cases, not about rules.
- Someone else on your team can run it and get the result you would have produced.

## Questions to ask yourself along the way

- Did the agent make a choice without telling me? Add a stop, or a rule.
- Did I make the same correction twice? It belongs in the skill.
- Am I checking something by eye that a script could check?
- Does the agent write the same helper every time? Make it a script in the skill.
- Is there a step where a wrong result would be costly or hard to undo? The agent should ask for approval before it.
