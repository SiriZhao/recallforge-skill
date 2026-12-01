<p align="center"><img src="assets/brand/recallforge-banner.svg" alt="RecallForge: AI learning and review for every subject" width="100%"></p>

<p align="center"><a href="README.md">简体中文</a> · <a href="https://github.com/SiriZhao/recallforge-skill/releases/latest">Releases</a> · <a href="#start-in-one-minute">Start in one minute</a> · <a href="docs/getting-started.md">Getting started</a></p>

# RecallForge

**Let AI understand your learning materials, then guide you through a real conversation.**

RecallForge is an open-source set of AI learning and review Skills. Use it for statistics, history, mathematics, languages, computer science, philosophy, lab courses, and more. Share your materials with an Agent and learn toward your own goal. No programming experience is required.

[![GitHub stars](https://img.shields.io/github/stars/SiriZhao/recallforge-skill?style=social)](https://github.com/SiriZhao/recallforge-skill/stargazers) [![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## What can you do with it?

| Need | How RecallForge helps |
| --- | --- |
| I have course materials and an exam coming | Inspects materials, maps the course, tests recall, finds weak areas, and guides practice and mock exams |
| I am new to the subject | Starts from the available materials and prerequisites, then teaches in small modules |
| I keep making the same mistakes | Tracks error types and schedules original variant questions and follow-up reviews |
| I study history, philosophy, languages, or lab courses | Practices timelines, concepts, short answers, arguments, experiments, and data interpretation |
| I want to continue later | Creates a copyable study-state snapshot for another conversation |

The project includes two Skills that can be used independently:

- **RecallForge** inspects PPT, PDF, scans, images, DOCX, notes, and past papers for course-grounded review.
- **Interactive Study** provides a cross-subject workflow for learning from scratch, chapter review, exam sprints, mistake-focused practice, mock exams, and continuing across chats.

## Start in one minute

### Ask your Agent to install it

In Codex or another Agent client with local file access, paste this prompt:

```text
Install RecallForge Interactive Study from
https://github.com/SiriZhao/recallforge-skill/tree/main/skill/interactive-study-review
Read the Skill installation instructions for your current Agent client, then
copy the complete folder into my user-level Skill directory. Preserve its folder
structure and do not overwrite other Skills. Validate SKILL.md and tell me how
to call it in a new conversation. Report only steps you actually completed.
```

The Agent should follow the installation rules for the client it is running in. Codex user-level paths are generally `%USERPROFILE%\.agents\skills\interactive-study-review` on Windows and `~/.agents/skills/interactive-study-review` on macOS/Linux. Start a new conversation and explicitly call the Skill after installation.

If the Agent cannot access GitHub or local files, [download the standalone Skill archive](https://raw.githubusercontent.com/SiriZhao/recallforge-skill/main/dist/interactive-study-review-v1.0.0.zip), extract it, and provide the whole folder to your Agent. See the [installation guide](docs/interactive-study.md) for other options.

### Try it without installing

Paste this into a regular chat:

```text
Use the RecallForge Interactive Study workflow to help me learn.
Subject: [subject]   Goal: [learn from scratch / review a chapter / exam sprint / focus on mistakes]
Read the materials I provide, then give me a short diagnostic. Teach one small
module at a time and let me answer before giving feedback. Grade against the
stated criteria, track mistake types and follow-up reviews, and give me a study
state snapshot I can copy to a future conversation.
```

## Subjects it supports

- **Statistics, mathematics, and physics** with conditions, formulas, intermediate steps, and partial credit.
- **Computer science** with code, pseudocode, and complexity analysis. Open-ended work is not reduced to multiple-choice questions.
- **History, philosophy, and languages** with timelines, concepts, active recall, source-based responses, writing, and translation.
- **Lab and applied courses** with variables, controls, procedures, data interpretation, and limits on conclusions.

### Example learning path for biostatistics

Start with the textbook, slides, exam scope, and a small number of past papers. Use past papers to understand question styles and grading. Reserve their original questions and answers for separate mock exams. Use original questions for daily teaching, diagnostics, drills, mistake review, and chapter exams. Study by chapter and module, retest mistakes over time, and use an original 100-point chapter exam. The default rule requires a score above 85 before moving to the next chapter, followed by cumulative review and a final mock exam.

## Try a subject-specific prompt

**Computer science**

```text
Use RecallForge Interactive Study. Subject: Data Structures. Goal: exam sprint.
I confuse BFS and DFS. Diagnose me with one question, then ask me to explain
the traversal order and complexity.
```

**History**

```text
Use RecallForge Interactive Study. Subject: Modern Chinese History. Goal: chapter review.
First ask me to recall the timeline, then practice concept distinctions and a
source-based response. Grade facts, chronology, argument, and evidence with
partial credit after I answer.
```

**Lab course**

```text
Use RecallForge Interactive Study. Subject: Plant Physiology Lab. Goal: learn from scratch.
Start with the experiment objective, guide me through variables, controls, and
observations, then check whether my conclusion goes beyond the data.
```

## Materials, answers, and grading

- Catalog textbooks, slides, exam scope, teacher examples, past papers, and original questions separately. Report files that could not be read.
- Reserve past-paper questions for separate mock exams. Use original questions for daily practice and chapter exams.
- Hide answers until the learner responds. Practice can give feedback after each answer. Mock exams withhold answers and scores until submission.
- Grade calculations and short responses against explicit criteria and award partial credit.
- Track question IDs, knowledge points, error types, scores, hints, variant questions, and next reviews in the study state.
- The default chapter exam is worth 100 points and requires a score **above 85** to pass. A score of 85 does not pass.

## Compatibility and boundaries

RecallForge uses native quiz controls when the host provides them. Otherwise, it interacts through regular chat, numbered choices, formulas, code, and short-answer input. The workflow can also be used in ordinary Chat by copying the start prompt and study-state snapshot.

Continue progress across conversations with a copyable snapshot. The project does not assume that an interface returns answers automatically or promise automatic Skill loading, cross-chat storage, or scheduled reminders across all clients. Material handling depends on your Agent and model provider. Share only content you are authorized to use.

## Documentation and downloads

- [Getting started](docs/getting-started.md) · [Codex installation](docs/codex.md)
- [Interactive Study installation](docs/interactive-study.md) · [Agent install prompt](docs/interactive-study-install-prompt.md)
- [Materials guide](docs/materials.md) · [FAQ](docs/faq.md) · [Troubleshooting](docs/troubleshooting.md)
- [Interactive Study Skill source](skill/interactive-study-review/SKILL.md) · [Study-state template](skill/interactive-study-review/templates/study-state.md)
- [Releases](https://github.com/SiriZhao/recallforge-skill/releases) · [MIT License](LICENSE)

RecallForge releases are published through GitHub Releases. The Interactive Study module is available from the main branch and as a standalone archive. Stars, issues, and contributions are welcome.
