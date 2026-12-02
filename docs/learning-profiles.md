# Learning profiles

Profiles use JSON so students can edit them without installing extra packages. The protocol is validated by `schemas/profile.schema.json` and `recallforge.interaction.profiles`.

| Profile | Intended use | Main settings |
| --- | --- | --- |
| `recallforge-default` | Maintainer's chapter-based review | Chinese, concise teaching, original daily practice, strict pass above 85, past papers in exams only |
| `recallforge-sprint` | Short preparation window | Short prompts, five-item rounds, exam-proximity review |
| `recallforge-deep` | Full conceptual learning | Longer explanations, two-item rounds, transfer practice |

A user override merges on top of a named profile. Supported fields include language, target score, strict chapter gate, pass threshold, question count, teaching depth, past-paper policy, exam feedback timing, UI preference, review strategy, skip behavior, and subject adapter.

Example override:

```json
{
  "language": "en-US",
  "questions_per_round": 2,
  "chapter_pass_threshold": 90,
  "teaching_detail": "full"
}
```

The learner can also change settings in natural language. The active choices belong in the state snapshot so a new conversation does not silently revert them.
