# RecallForge state snapshot

Paste this compact JSON at the start of a new conversation. Keep source files
outside the snapshot and use their stable ids.

```json
{
  "state_version": 1,
  "session_id": "session-id",
  "course_id": "course-id",
  "subject": "subject",
  "language": "zh-CN",
  "mode": "chapter_review",
  "profile_id": "recallforge-default",
  "profile_overrides": {},
  "source_refs": [],
  "chapter_id": "chapter-1",
  "module_id": "module-1",
  "current_question_id": null,
  "current_card_id": null,
  "pending_answers": {},
  "hints_by_question": {},
  "attempted_count": 0,
  "correct_count": 0,
  "score_percent": null,
  "wrongbook_ids": [],
  "wrongbook": [],
  "pending_reviews": [],
  "cards": {},
  "mastery": {},
  "chapters": {},
  "exam": {},
  "quiz": {},
  "last_event_id": null
}
```
