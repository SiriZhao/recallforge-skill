# RecallForge

RecallForge is an interactive, adaptive, multimodal, cross-disciplinary AI learning and review system. It turns a capable AI host into a structured study environment that inspects course material, teaches one module at a time, collects real answers, diagnoses mistakes, schedules review, and runs delayed-feedback exams.

The core product is a host-executed Agent Skill. The optional Python toolkit adds deterministic material processing, local state, scoring helpers, event replay, card export, and developer integration. Students can start in ordinary chat without Python or an API key.

[简体中文](README.zh-CN.md) · [Releases](https://github.com/SiriZhao/recallforge-skill/releases) · [Issues](https://github.com/SiriZhao/recallforge-skill/issues)

## What the learner gets

- Source audit for PDFs, scans, slides, documents, images, tables, formulas, notes, and exam references.
- A knowledge map built from the supplied material instead of a long generic summary.
- Retrieval first, short teaching, original practice, process scoring, and adaptive next steps.
- A rolling wrongbook with diagnosis, variation questions, and later re-tests.
- An honest progress dashboard backed by returned answers and interaction events.
- Flashcards for concepts, formulas, confusing pairs, timelines, and mistakes, with TSV export.
- Original chapter assessments scored out of 100. The default gate is strictly above 85.
- Fixed exam workspaces with delayed feedback and explicit past-paper isolation.
- Compact state snapshots and event ids for cross-session resume and duplicate-safe retries.

## One-minute start

In ordinary chat, paste this prompt and attach your material.

```text
Use RecallForge. First inspect the material I provide and build a source-grounded
chapter and module map. Then teach one module at a time with active recall and
original practice. Track only answers I submit. Keep past-paper questions isolated
for a later mock exam. Use interactive controls when the host returns their state,
otherwise give me a compact structured answer block. Default language: Chinese.
```

To resume in a new chat, paste the JSON snapshot from `skill/recallforge/templates/study-state.md` and attach only sources that are not already indexed.

## Install a Skill

Download `recallforge-skill-v3.0.0.zip` from the [v3.0.0 release](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0), extract it, and copy the `recallforge` directory into the host's user Skill directory. The archive includes the install scripts and all progressive reference files.

The portable source of truth is `skill/recallforge/`. The Plugin archive is generated from that directory during release builds. The old standalone `interactive-study-review` Skill is merged into RecallForge v3. Existing users should remove that folder after installing v3.

## Interactive learning protocol

RecallForge uses a small host-neutral event protocol. The Python reducer accepts `QuestionPresented`, `AnswerSelected`, `AnswerSubmitted`, `AnswerGraded`, `HintRequested`, `CardFlipped`, `CardRated`, `QuizCompleted`, `ExamSubmitted`, `MistakeRecorded`, `ReviewScheduled`, `MasteryUpdated`, and `ChapterPassed` events.

Each event carries a `session_id`, unique `event_id`, timestamp, mode, and structured payload. The reducer ignores a duplicate event id, so a host can retry a submission safely. If a host renders a control without returning its value to the model, RecallForge does not update mastery and prints a copyable text event instead.

### Component behavior

| Component | Supported behavior | Text fallback |
| --- | --- | --- |
| Quiz Engine | single choice, multi-select, true/false, fill, numeric, calculation, written, code, sort, match, material analysis, composite | numbered answer or structured submission |
| Flashcard Engine | flip, rate, next, due queue, mistake cards, TSV export | front, answer, rating block |
| Learning Dashboard | chapter/module, attempts, accuracy, score, mastery, wrongbook, next action | compact progress table |
| Wrongbook | filter, diagnose, retry, variation, resolve history | topic and mistake commands |
| Exam Workspace | fixed version, points, navigation, mark for review, final submit, delayed grading | numbered paper and final submission block |

The local protocol is tested in `tests/test_interaction_protocol.py`. Native UI behavior depends on the host and is recorded separately in `verification/host-verification.json`.

The repository does not ship a separate learning web page. The Skill asks the current AI host for its available native chat interaction and returns a structured event only when the host sends the learner's result back to the model.

## Host support

| Host | Package and text path | Native interactive path | Current repository evidence |
| --- | --- | --- | --- |
| ChatGPT | supported through Skill or ordinary chat | use native Chat controls that return state | Skill and fallback validated locally, remote account not verified here |
| Claude | supported through Skill or ordinary chat | use native chat interaction exposed by the current host | adapter contract and fallback validated locally, remote host run not verified here |
| Codex and other Agent Skill hosts | supported when Skill discovery or manual loading is available | capability report decides | local package and protocol validated |
| Other AI platforms | generic adapter and text fallback | add a capability report before claiming support | not verified |

Capability status is explicit. `confirmed`, `available_locally`, `not_verified`, `unsupported`, and `requires_authorization` are never treated as interchangeable.

## Default learning strategy

`skill/recallforge/profiles/default.json` is the official `RecallForge Default` profile. It preserves the maintainer's tested study habits for courses such as biostatistics and experimental design.

Material audit → knowledge map → chapter/module teaching → original focused practice → grading and diagnosis → rolling wrongbook review → original chapter assessment → cumulative review → final mock exam.

The profile defaults to Chinese, concise explanations, retrieval before lecture, original daily questions, real partial-credit scoring, strict chapter completion above 85, explicit skip with a remediation task, and exam-only use of past-paper questions. `sprint.json`, `deep.json`, and user JSON overrides are also supported.

## Subject adapters

The Skill routes by observed task rather than forcing every subject into one question type.

- Mathematics, statistics, and engineering preserve formulas, assumptions, units, intermediate steps, and numerical tolerance.
- Computer science supports code reading, debugging, pseudocode, complexity, and execution when the host actually provides it.
- History, politics, and philosophy use timelines, concepts, causal chains, source-bounded essays, and comparison cards.
- Biology, agriculture, chemistry, and lab courses preserve variables, controls, procedures, images, structures, and evidence boundaries.
- Language learning and custom subjects can define their own question and rubric adapters.

## Optional Python toolkit

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python -m pytest
```

The toolkit is organized as ingestion, knowledge, student, tutor, planner, state, reporting, i18n, benchmark, CLI, and `interaction`. Optional ingestion dependencies cover PDF, PPTX, DOCX, image, and OCR workflows. No broker, API key, or remote model is required by the core package. Mastery remains evidence-based and provisional until independent variation and repeat performance support a stable label. Partial credit is carried into the stored score mean.

## Developer layout

```text
skill/recallforge/       portable Skill and progressive references
recallforge/             optional deterministic Python engine
schemas/                 state, event, profile, question, and host schemas
scripts/                 reproducible build, install, and validation tools
recallforge-plugin/      Plugin manifest and brand assets only
tests/                   unit, integration, behavior, packaging, and protocol tests
verification/             explicit local and external-host evidence records
```

## Validation

Local validation covers the Python suite, schema loading, profile rules, strict 85 boundary, event replay and idempotency, exam submission state, flashcard export, material processing, Skill structure, plugin staging, checksums, and clean-room package checks.

Run the release gate with:

```powershell
python scripts/build_release.py
python scripts/validate_release_gate.py
```

Remote ChatGPT and Claude UI sessions, device layout, and callback delivery are external checks. The repository records them as pending until a real host session supplies evidence.

## License and contribution

RecallForge is released under the MIT License. Read [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and the developer guides in `docs/` before opening a pull request. Issues, subject adapters, host capability reports, behavior fixtures, and documentation improvements are welcome.
