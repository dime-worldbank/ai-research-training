---
layout: default
title: "Making Your Workflows AI-Enabled"
permalink: /sessions/ai-enabled-workflows/
---

[← Back to the AI Roadmap series](../../)

# Making Your Workflows AI-Enabled

Materials for the session on turning a task you do over and over into a reusable AI skill.

Generic AI tools do generic tasks. The tasks that take your time are usually specific to you or your team: a data-cleaning routine, a recurring report, a way of reading documents that only you know the rules for. This session shows how to capture those steps, conventions and judgment calls so that an AI coding agent (GitHub Copilot or Claude Code in VS Code) follows them the same way every time, and stops for your approval where it matters.

We work through one real example from start to finish: reading the "lessons" sections of World Bank project evaluations and turning them into a table of single lessons sorted into themes. It stands for a pattern that is common in research: a lot of text with the information scattered through it, which has to be extracted and then summarized. The steps are the same for any repeated task:

1. **By hand.** Do two cases yourself and say out loud what you are doing.
2. **Experiment.** Ask the agent to do a few more, and correct it until the result is what you want. Add a check, a way to review, or a reference list each time a problem calls for one.
3. **Write it down.** Have the agent turn your corrections into a skill and a memory file.
4. **Run and check.** Start a fresh chat, run the skill on new cases, and look at the result.
5. **Repeat.** Each round of corrections goes back into the skill.

**Objective:** leave with the first version of a skill for one of your own recurring tasks, and a routine for improving it.

> **Short on time or can't install things?** You can just **watch**. The example runs live, and everything here stays available afterward so you can repeat it on your own machine.

## In this folder

- [`slides/`](./slides/): **[view the slide deck](https://dime-worldbank.github.io/ai-research-training/sessions/ai-enabled-workflows/slides/)**
- [`materials/icr-lessons.zip`](https://github.com/dime-worldbank/ai-research-training/raw/refs/heads/main/sessions/ai-enabled-workflows/materials/icr-lessons.zip): the demo project, with 48 lessons texts, two coded by hand, and the checks and the skill at three stages ([details and prompts](./materials/README.md))
- [`materials/your-own-workflow.md`](./materials/your-own-workflow.md): a one-page guide with prompts for doing the same with your own task
- [`materials/agent-workflow-builder.zip`](https://github.com/dime-worldbank/ai-research-training/raw/refs/heads/main/sessions/ai-enabled-workflows/materials/agent-workflow-builder.zip): a small helper skill for any repeated task. It reads your earlier sessions for what you corrected repeatedly, builds a review sheet, writes down what you and the agent worked out as a skill, and keeps approved cases as a test set. Also in our [skills library](https://github.com/dime-worldbank/coding-agents-hub/tree/main/skills-library)
- this README: session overview and setup

## Before the session

Please set these up beforehand (about 10 minutes) if you want to follow along on your own machine.

### 1. Visual Studio Code

Install **Visual Studio Code**. You can do it yourself using the **Software Center**.

### 2. Access to an AI assistant in VS Code

You need **one** of these, signed in inside VS Code:

- **GitHub Copilot**: your World Bank GitHub account connected to Copilot, signed in to the Copilot Chat extension. Follow these [steps to request access to GitHub Copilot](https://worldbankgroup.service-now.com/wbg?id=wbg_knowledge_article&sys_id=7fc2d03d973b8b1096cafee6f053af2c&table=kb_knowledge&searchTerm=github%20copilot&spa=1). In the comments section of the request, state that you are requesting access to GitHub Copilot; **or**
- **Claude account linked to VS Code**: the Claude Code extension, signed in with a personal or team Claude account.

Either one works. Quick test: open the chat panel in VS Code and confirm it responds.

> New to VS Code or to GitHub Copilot? Follow the [coding agent setup slides](https://dime-worldbank.github.io/ai-research-training/bootcamp/sessions/day-0/setup-coding-agent/) from the AI bootcamp.

### 3. A task of your own

Come with a task you find yourself doing over and over. The more specific to your work, the better. Bring any code, templates or notes you already use for it, and two or three real cases: inputs you have already processed by hand, with the result you produced.

**Do not include private, confidential or restricted data.**

### 4. The helper skill (optional)

To use it on your own task, download [agent-workflow-builder.zip](https://github.com/dime-worldbank/ai-research-training/raw/refs/heads/main/sessions/ai-enabled-workflows/materials/agent-workflow-builder.zip), unzip it, and put the `agent-workflow-builder` folder into `.agents/skills/` inside your project folder. We do this together in the session.

### 5. The demo project (optional)

To repeat the example from the session, download [icr-lessons.zip](https://github.com/dime-worldbank/ai-research-training/raw/refs/heads/main/sessions/ai-enabled-workflows/materials/icr-lessons.zip) and unzip it. The scripts in the example use R with no extra packages. You can follow the session without R; the agent then cannot run the checks for you.

## Setup checklist

- [ ] VS Code installed
- [ ] Claude Code **or** GitHub Copilot working in VS Code (chat opens and responds)
- [ ] A recurring task of your own, with two or three cases you have already done by hand
- [ ] Demo project downloaded *(optional)*

## Data and acknowledgement

The demo uses the lessons sections of 48 project evaluations, a sample from IEG's open dataset *World Bank Project Lessons* (CC BY 4.0) as prepared in: Agapitova, N., Nedayvoda, A., Winkler, S., de Rothschild, A., Ertekin, E. and Lenoble, S. (2026). *Reproducibility package for "Innovation Patterns in the World Bank Group Portfolio"*. World Bank. <https://doi.org/10.60572/f3ma-2q12>

The example builds on a colleague's work synthesizing these lessons across the full dataset.

## Questions

dimeanalytics@worldbank.org
