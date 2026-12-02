# Interactive learning

RecallForge requests native chat interaction from the current AI host when the host exposes it. The Skill does not ship a learning webpage or a separate UI runtime. A control action that stays inside the host does not update model-side mastery until the answer or event returns.

## Component lifecycle

| Component | States | Events | Model update |
| --- | --- | --- | --- |
| Quiz | presented → edited → submitted → graded | `QuestionPresented`, `AnswerSelected`, `AnswerSubmitted`, `AnswerGraded`, `QuizCompleted` | Counts attempts and points only after a returned grade |
| Flashcard | front → back → rated → scheduled | `CardFlipped`, `CardRated`, `ReviewScheduled` | Updates the card interval suggestion and due queue from the rating |
| Wrongbook | recorded → filtered → variation → retested → resolved or due again | `MistakeRecorded`, `ReviewScheduled`, `AnswerGraded` | Preserves the cause, source, retest history, and current status |
| Exam | fixed → in progress → submitted → graded | `QuestionPresented`, `AnswerSubmitted`, `ExamSubmitted`, `AnswerGraded` | Locks answers at hand-in and accepts grades after submission |
| Chapter | learning → assessment → passed or remediation | `ChapterPassed` | Passes only when score exceeds the configured threshold, which defaults to 85/100 |

## Event envelope

Every event has a stable `event_id`, `session_id`, timestamp, interaction mode, and object payload. A host retry must reuse the same event id. The reducer ignores an already processed id, while a new attempt gets a new id even when it uses the same question.

```json
{
  "event_type": "AnswerGraded",
  "event_id": "evt-unique",
  "session_id": "session-unique",
  "occurred_at": "2026-12-01T12:00:00+08:00",
  "mode": "practice",
  "question_id": "ORIG-STAT-001",
  "card_id": null,
  "payload": {
    "correct": false,
    "score": 0.5,
    "max_score": 1,
    "topic_id": "conditional-probability",
    "mistake_type": "condition_omitted"
  },
  "schema_version": 1
}
```

Validate event structure with `schemas/interactive_event.schema.json`. The Python helpers are in `recallforge/interaction/events.py`, `state.py`, `engine.py`, and `flashcards.py`. They are deterministic transport and state helpers. They do not execute code answers, judge every discipline-specific rubric, or implement FSRS.

## Exam protection

The exam workspace freezes question ids, point values, source class, and paper version. Before submission, the host interaction returns only the learner's answer and paper status. It withholds scoring feedback. A host or model receives the answer record after hand-in and returns grade events in a later step.

For a real past-paper simulation, use `PAST-` question ids and a dedicated exam version. Practice sets use original ids. Keep paper answer keys and rubrics within the trusted grading context.

## Text fallback

When a host has no callback, show the learner a compact JSON event block. Leave state unchanged until they submit it. The `interaction emit` and `interaction reduce` CLI commands help create or replay those event records.

```powershell
recallforge interaction emit AnswerSubmitted --session S1 --mode practice --question ORIG-STAT-001 --payload '{"answer":"..."}'
recallforge interaction reduce events.jsonl --course biostatistics --subject "Biostatistics and Experimental Design"
```

Host acceptance belongs in the actual AI product. Use the manual verification checklist to confirm that the native component renders, the learner can submit an answer, and the result returns to the model. The deterministic Python tests cover the protocol without pretending to verify a remote host.
