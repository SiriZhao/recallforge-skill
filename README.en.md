# RecallForge

[简体中文](README.zh-CN.md) · [Releases](https://github.com/SiriZhao/recallforge-skill/releases) · [Report an issue](https://github.com/SiriZhao/recallforge-skill/issues/new/choose)

RecallForge is an open-source learning Skill for AI chat. Give it your course materials and a goal. It maps the course, teaches one manageable topic at a time, asks original questions, and uses your submitted answers to decide what to review next.

A **Skill** is a folder of instructions and supporting files that a compatible AI agent can load. You can try the workflow in ordinary chat first. Installing the Skill gives the agent reusable access to its profiles, grading rules, and subject guides. Both paths work without Python or a separate API key.

## Start here

| What you want | Where to start |
| --- | --- |
| Try it now on a phone or computer | Paste the prompt in [Try it without installing](#try-it-without-installing) |
| Ask an agent to install it for you | Copy the [installation prompt](#ask-an-agent-to-install-it) into Codex or another agent with file access |
| Install it yourself | Follow [Manual installation](#manual-installation) for your host |
| Change how it teaches you | See [Make it yours](#make-it-yours) |
| Build or contribute | See [Contribute and develop](#contribute-and-develop) |

## Try it without installing

1. Open a new ChatGPT or Claude chat. If you have a syllabus, lecture notes, or a textbook chapter, attach one small file first. Label any past papers separately.
2. Copy the prompt below. Change the subject, time, and language. With no file, give the topic and your current level.
3. Answer the first question and look for feedback on your reasoning. You can ask for a hint, change the pace, or pause and export a study snapshot.

```text
Use the RecallForge study workflow. I have 30 minutes to learn one-way ANOVA.
Teach in English and retain standard statistical terminology.
Inspect my attachments and identify their role and any unreadable sections.
If no material is attached, use a clearly labeled original example.
Give me a short topic map, teach one small module, then ask an original question.
Use native chat controls if my answer can reach you. Otherwise ask for a short chat reply.
Grade the reasoning for partial credit, explain the first mistake, and give a new variant.
Reserve past-paper questions and their answers for a mock exam I explicitly start.
Track progress only from answers I submit.
```

For an example without your own materials, use the bundled mini-course. [Open the sample](skill/recallforge/assets/self-test/mini-course.md).

## Install and load the Skill

### Choose a package

| Download or source | Use it for |
| --- | --- |
| `recallforge-skill-v<version>.zip` | Skill uploads and copying the full Skill folder to an agent |
| `recallforge-plugin-v<version>.zip` | Hosts with a compatible Codex Plugin import path |
| `skill/recallforge/` in the repository | Trying or developing the v3 candidate from source |

Use the version shown on the Releases page. This README documents the v3 candidate. If the v3 ZIP is absent from Releases, use the candidate source. On GitHub, switch to `codex/recallforge-v3.0.0`, choose **Code → Download ZIP**, and unzip it. The full folder you need is `skill/recallforge/`. For a host that requires a Skill ZIP, compress that single folder so the archive contains `recallforge/SKILL.md` and its sibling folders. For the generated Plugin ZIP, follow the developer build steps below. [Releases](https://github.com/SiriZhao/recallforge-skill/releases)

### Ask an agent to install it

Paste this into Codex or another agent with network and file access. Choose user scope for all your projects or project scope for the current workspace.

```text
Install RecallForge v3 from https://github.com/SiriZhao/recallforge-skill
for my current AI agent. Use user scope. Use the official v3 Skill ZIP if it
is published. Otherwise use skill/recallforge from branch
codex/recallforge-v3.0.0 and tell me the exact commit used.

Identify this host's supported Skill directory first. Install the whole
recallforge folder with SKILL.md, workflows, references, profiles, and adapters.
If RecallForge already exists, tell me its location and back it up before replacing it.
Keep my study files, snapshots, and other Skills intact.
Verify the installed SKILL.md path and its name: recallforge header.
Tell me how to open a new session, invoke the installed Skill, and run self-test.
If you cannot access my local files or this host uses an upload picker,
give me the package and exact manual steps and report which step remains.
```

### Manual installation

**ChatGPT with a Skills upload option**

1. Download or prepare the **Skill ZIP** above. Keep it zipped for the upload step.
2. From the ChatGPT sidebar open **Plugins → Skills → Add → Upload from your computer**. Choose the ZIP and wait for the scan to complete. If the Skills tab or upload option is absent, use the ordinary-chat prompt.
3. Start a new chat and ask `Use the installed RecallForge Skill and run self-test.` Check the installed Skills list and the test output before starting a real study session. [ChatGPT guide](docs/chatgpt.md) · [OpenAI Skills documentation](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

**Claude with custom Skills**

1. Open Claude and check **Customize → Skills**. If required, enable code execution and file creation in the account settings or ask the workspace administrator.
2. Upload the **Skill ZIP** and enable RecallForge. Start a new chat and ask `Use the installed RecallForge Skill and run self-test.`
3. If custom Skills are unavailable, start with the ordinary-chat prompt. [Claude guide](docs/claude.md) · [Claude Skills documentation](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

**Codex on Windows, macOS, or Linux**

1. Unzip the Skill package. Open the folder that directly contains `SKILL.md`. It should also contain folders such as `workflows/` and `profiles/`.
2. Copy the whole `recallforge` folder into one of these directories. Create the parent folders if needed.
   - Windows user scope. Paste `%USERPROFILE%\.agents\skills` into File Explorer’s address bar.
   - macOS or Linux user scope. Open `~/.agents/skills` in your file manager. In Finder, press **Shift–Command–G** and paste the path.
   - Project scope. Use `<project>/.agents/skills` and open Codex from that project.
3. Check the final layout `.agents/skills/recallforge/SKILL.md`. Avoid an extra folder level from extraction.
4. Open a new session and send `$recallforge self-test`. If available, select RecallForge in the Skills picker. A successful bundled self-test reports `Status: READY`. [Codex guide](docs/codex.md) · [OpenAI Agent Skills documentation](https://developers.openai.com/codex/skills)

**Claude Code, other agents, and Plugins**

- For Claude Code, copy the full folder to `~/.claude/skills/recallforge/` or `.claude/skills/recallforge/` in your project. Start a fresh session and invoke `/recallforge self-test` or ask Claude to use RecallForge by name. [Claude Code Skills](https://code.claude.com/docs/en/skills)
- For another Agent Skills host, use its documented Skill path and invocation. For a file-aware agent with manual loading, ask it to read `skill/recallforge/SKILL.md` and follow the referenced workflow files as needed. [Compatible hosts](docs/compatible-hosts.md)
- For a host that imports a compatible Codex Plugin, use its Plugin manager with the generated Plugin package or extracted directory as required by that host. Verify that the Plugin lists the bundled RecallForge Skill. If that import path is absent, install the standalone Skill instead. [Plugin source](recallforge-plugin)

### Verify, update, or remove

- If the agent cannot find RecallForge, check the final file path, the host’s installed Skills list, and whether you opened a new session from the right project. If the self-test cannot find its fixture, copy the entire Skill folder again.
- To upgrade, export your study snapshot, back up custom files, and replace or re-upload RecallForge. Once the new version loads, disable the old `interactive-study-review` entry if present. [Migration guide](docs/migration-v3.md)
- To remove it, use the host’s Skills or Plugin manager, or remove only the installed `recallforge` directory. Keep any study snapshots you plan to reuse. [Troubleshooting](docs/troubleshooting.md)

## Run a study session

| Say this | What happens |
| --- | --- |
| “Map these slides and teach module one.” | RecallForge builds a source-grounded map, then teaches and tests a small section. |
| “Review my mistakes. Give me new calculation questions.” | It diagnoses the weak topic and creates variations for retesting. |
| “Quiz me with five flashcards and record my ratings.” | It prompts recall before revealing each answer and schedules review from the ratings you submit. |
| “Start an original chapter exam.” | It fixes the paper and point values, then grades after you hand it in. |
| “I have two days and three exams. Help me plan.” | It prioritizes deadlines, weak areas, and the time you have. |
| “Stop here and export a compact study snapshot.” | It summarizes your place in the course, scores, mistakes, reviews, and source index. |

Use native choices or inputs when your chat exposes them and returns your response. You can always reply in chat, for example `Q1 B`, `Q2 A,C`, or `Q3 12.6, with my working below`. If clicking does not return a result, send the answer in chat. To resume, paste the snapshot into a new chat and reattach any materials that the new session needs to read. [Interaction guide](docs/interactive-learning.md) · [State protocol](docs/state-protocol.md)

RecallForge preserves source locations and flags missing or unreadable content. You can attach PDFs, slides, notes, scans, or diagrams when your host accepts those formats. You can also paste a short excerpt with its page number. [Material handling](docs/materials.md)

## Make it yours

### Change the study plan in chat

```text
Use the sprint profile. Explain in Chinese and keep the English technical terms.
I have 45 minutes. Ask two calculation or written questions per round.
Give partial credit for the correct setup and show the rubric after I submit.
Skip chapter 2 for now and keep a remediation task in my plan.
Keep these preferences when you export my next study snapshot.
```

| Profile | When to use it |
| --- | --- |
| **RecallForge Default** | Chapter-based review with concise teaching, active recall, original practice, and rolling retests. An original chapter test passes above 85/100. |
| **Sprint** | Prioritize high-value topics near an exam. |
| **Deep** | Spend more time on explanations, reasoning, and transfer to new problems. |

### Save reusable settings

Give the Skill a named profile and your JSON overrides. Ask it to confirm the effective settings. Keep this small file alongside your exported snapshot and reuse it for a new course.

```json
{
  "language": "en-US",
  "target_score": 92,
  "questions_per_round": 2,
  "chapter_pass_threshold": 90,
  "strict_chapter_gate": true,
  "teaching_detail": "full"
}
```

With these settings the passing score is strictly above 90. For a custom rubric, describe the points for each step, error handling, and when feedback appears. For a custom subject adapter, give the Skill one representative question, references, acceptable answer forms, and scoring criteria. Developers can extend the source adapters or host capability declarations. [Profiles](docs/learning-profiles.md) · [Profile schema](schemas/profile.schema.json) · [Subject adapters](docs/subject-adapters.md) · [Host adapters](docs/compatible-hosts.md)

## Host capabilities and validation

| Host | Entry point | Native interaction evidence |
| --- | --- | --- |
| ChatGPT | Ordinary chat prompt or Skills upload where offered | Native controls and answer return remain pending real-host verification |
| Claude | Ordinary chat prompt or custom Skills where offered | Native controls and answer return remain pending real-host verification |
| Codex, Claude Code, and other agents | Skill discovery or file-based loading | Control availability depends on the current host |
| Other AI chat products | Copy the study prompt | Chat text is the portable fallback |

Local automation covers scoring, exam state, event replay, and package integrity. The host owns the chat interface. Progress updates require an answer or event that actually reached the session. Use the copyable acceptance prompt to report what worked in your account and device. [Host acceptance guide](docs/manual-verification.md) · [Verification record](verification/host-verification.json)

## How RecallForge is built

The host discovers `SKILL.md` from its name and description. When a learner asks to study, review, or take an exam, RecallForge selects a workflow and loads the relevant rules, profile, and subject guidance. This keeps a short flashcard session from loading the entire course and exam playbook.

| Layer | Implementation | What to edit |
| --- | --- | --- |
| Skill and teaching rules | Markdown, YAML front matter, and JSON profiles | `skill/recallforge/SKILL.md`, `workflows/`, `references/`, `profiles/`, `adapters/` |
| Chat interaction | Host capability declarations, learner-visible question intents, and versioned events | `schemas/` and `recallforge/interaction/` |
| Optional local toolkit | Python 3.10+, argparse CLI, setuptools packaging | `recallforge/` and `pyproject.toml` |
| Optional document parsing | pypdf, PyMuPDF, python-pptx, python-docx, Pillow and pytesseract | `recallforge/ingestion/` |
| Quality and packaging | pytest, jsonschema, GitHub Actions, PowerShell and shell installers, ZIP and TAR.GZ builds with SHA256 | `tests/`, `scripts/`, `.github/workflows/` |

A question intent carries the prompt, choices where applicable, point value, and session and question IDs. The host owns the interface. A returned answer is scored against the teaching rubric, and the resulting event can update progress or schedule a retest. Exam keys stay with the grading side until hand-in. The Python toolkit offers deterministic event replay and state snapshots for local integrations. Installed Skill sessions can follow the same workflow through chat alone.

```mermaid
flowchart LR
    A[Materials and study goal] --> B[Skill selects workflow and profile]
    B --> C[Host presents question]
    C --> D[Learner submits answer]
    D --> E[Grade and diagnose]
    E --> F[Update progress and schedule review]
    F --> B
```

### Where to start as a contributor

- **Teaching change.** Edit one workflow and add a short before-and-after study transcript using original material.
- **Profile or subject adapter.** Supply a small example with a prompt, expected answer forms, and points for partial credit. Validate the JSON against the profile schema when applicable.
- **Host adapter.** Document supported controls and result return, then test a real submission and the chat fallback separately. Include sanitized evidence and the date, model, and host surface.
- **Protocol or Python change.** Run the focused tests and check that an older snapshot can still resume. Changes to event fields should cover serialization, replay, and repeated delivery.

[Architecture guide](docs/architecture.md) · [Schema and state guide](docs/state-protocol.md) · [Issue tracker](https://github.com/SiriZhao/recallforge-skill/issues)

## Contribute and develop

You can contribute without writing code. Share a reproducible study-flow issue, improve either README and its translation, contribute a self-authored example, or submit a host test with the platform, account tier, and sanitized evidence. Keep private course materials, keys, and study snapshots out of public issues and commits.

1. Fork the repository. Clone your fork and create a focused branch from the base named in the issue or pull request.
2. Edit the source Skill in `skill/recallforge/`, optional Python tooling in `recallforge/`, or contracts in `schemas/`. Release scripts generate the Plugin payload from the same Skill source.
3. Run the relevant checks below. Open a pull request with the learner-facing change, your test commands, and any host behavior still awaiting a live check.

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python scripts/build_release.py
python scripts/validate_release_gate.py
python -m pytest
```

The build writes the Skill and Plugin archives and checksums to `dist/`. Back up any files you put there before rebuilding. The Python toolkit supports local material processing, scoring and state replay. Run `python -m recallforge --help` to browse the commands.

[Contributing](CONTRIBUTING.md) · [Architecture](docs/architecture.md) · [All documentation](docs/README.md) · [Security](SECURITY.md) · [MIT License](LICENSE)
