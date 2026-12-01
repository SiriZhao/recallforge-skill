# RecallForge Interactive Study

**Turn any course into a clear, interactive review you can continue later.**

RecallForge Interactive Study is a reusable learning Skill for AI agents. It works across humanities, sciences, computing, languages, lab courses, and professional learning. Tell your agent what you are learning, or share the materials you have. It checks the materials first, then guides you through one small step at a time instead of overwhelming you with a long lecture.

**You do not need to know how to code.** If your agent can access local files, you can ask it to install the Skill using the prompt below.

> [简体中文](README.md) · [Agent install prompt](INSTALL-PROMPT.zh-CN.md) · [Installation guide](INSTALL.md) · [Study-state template](templates/study-state.md)

## Start in one minute

### Option 1: Ask your agent to install it

Open Codex or another agent client and send:

```text
Install RecallForge Interactive Study from
https://github.com/SiriZhao/recallforge-skill/tree/main/skill/interactive-study-review
Check the Skill installation instructions for your current client, then copy the
entire folder to my user-level Skill directory. Preserve the folder structure and
do not overwrite other Skills. Validate SKILL.md and tell me how to call the
Skill in a new conversation. Report only steps you actually completed.
```

If your agent cannot access GitHub or local files, download and extract the repository ZIP, then provide the `skill/interactive-study-review` folder to your agent. See the [installation guide](INSTALL.md) for manual steps.

### Option 2: Start learning now

You can try the workflow without installing anything. Paste this prompt into a chat that can read your materials, then fill in the subject and goal:

```text
Use the RecallForge Interactive Study workflow to help me learn.
Subject: [subject]   Goal: [learn from scratch / review a chapter / exam sprint / focus on mistakes]
Read the materials I provide, then give me a short diagnostic. Teach one small
module at a time and let me answer before giving feedback. Grade against the
stated criteria, track mistake types and follow-up reviews, and give me a study
state snapshot I can copy to a future conversation.
```

## How it guides learning

| Situation | What it does |
| --- | --- |
| Starting from scratch | Checks available materials and prerequisites, then builds small modules |
| Reviewing a chapter | Maps the chapter and uses a short diagnostic to find gaps |
| Exam preparation | Uses the scope, time available, and demonstrated weak areas to set priorities |
| Focusing on mistakes | Tracks error types and schedules variant questions for later review |
| Taking a mock exam | Fixes question IDs, points, and version, then grades after submission |
| Continuing in another chat | Resumes from a copyable study-state snapshot |

### Subjects it supports

- **Biostatistics, mathematics, and physics** with conditions, derivations, calculation steps, and partial credit.
- **Computer science and languages** with code, pseudocode, writing, translation, or spoken explanations.
- **History, philosophy, and other memory or concept courses** with timelines, distinctions, active recall, and short responses.
- **Lab and applied courses** with variables, controls, procedures, data interpretation, and limits on conclusions.

### Example based on Nanjing Agricultural University biostatistics

Start by reviewing the textbook, lecture slides, exam scope, and a small number of past papers. Use past papers to understand question style and scoring. Keep their original questions and answers for separate mock exams, and use original questions for daily teaching and practice. Move through chapters and modules, retest mistakes over time, and use a 100-point original chapter exam. The default promotion rule requires a score above 85 before moving to the next chapter, followed by cumulative review and a final mock exam.

## Example prompts

```text
Use RecallForge Interactive Study.
Subject: Data Structures. Goal: exam sprint.
I confuse BFS and DFS. Diagnose me with one question, then ask me to explain
the traversal order and complexity.
```

```text
Use RecallForge Interactive Study.
Subject: Modern Chinese History. Goal: chapter review.
First ask me to recall the timeline, then practice two concept distinctions and
one source-based response. Let me answer before grading facts, chronology,
argument, and evidence, with partial credit.
```

```text
Use RecallForge Interactive Study.
Subject: Plant physiology lab. Goal: learn from scratch.
Start with the experiment objective, then guide me through variables, controls,
and observations. Finally, check whether my conclusion goes beyond the data.
```

## Practice rules

- Catalog supplied textbooks, slides, exam scope, teacher examples, and past papers separately. Report files that could not be read.
- Reserve original past-paper questions for separate mock exams. Use original questions for daily diagnostics, teaching, drills, mistake review, and chapter exams.
- Hide answers until the learner responds. Practice can give feedback after each answer, while mock exams withhold answers and scores until submission.
- Grade calculations and short responses against explicit criteria, preserving correct steps and awarding partial credit.
- Track each question ID, knowledge point, error type, score, hints, variant question, and next review.
- The original chapter exam is worth 100 points. The default rule requires a score **above 85** to advance. A score of 85 does not pass.

## Chat and privacy boundaries

The Skill uses native quiz controls when the current client provides them. Otherwise, it interacts through regular chat, formulas, code, and numbered choices. Questions and grading do not depend on one specific interface.

Study progress is continued with a copyable snapshot. The Skill does not assume answers are automatically returned by the UI, and it does not claim automatic cross-chat storage or scheduled reminders. Your chosen agent and model provider determine how your materials are handled. Share only content you are authorized to use.

## Contents

- [Installation and use](INSTALL.md)
- [Agent install prompt](INSTALL-PROMPT.zh-CN.md)
- [Cross-chat study-state template](templates/study-state.md)
- [Question log template](templates/session-log.md)
- [Mock-exam blueprint](templates/exam-blueprint.md)
- [Four subject acceptance examples](examples.md)
- [Core Skill instructions](SKILL.md)

## About the project

RecallForge is an open-source AI learning Skill project. You can install `skill/interactive-study-review` as a standalone Skill folder. The module follows the MIT License of the parent repository. If your client supports automatic Skill discovery, follow its instructions. Otherwise, use the agent install prompt or paste the study prompt directly into chat.
