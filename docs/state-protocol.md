# Learning state protocol

`schemas/learning_state.schema.json` defines the compact v1 snapshot used for cross-session resume. The snapshot retains the active course, subject, profile and overrides, chapter and module, answer counts, pending answer submissions, hint use, topic mastery states, mistake details, review dates, exam state, and the last event id.

Source files remain outside the snapshot. Keep `source_refs` as stable ids and reattach material only when the current host cannot access the original source. Keep detailed raw transcripts outside snapshots unless a learner needs a specific answer restored.

The Python reducer applies events in order and ignores repeated `event_id` values. `compact_snapshot()` omits event history and limits wrongbook and review lists to recent records. Callers that need to replay a full history should store the JSONL event log separately and include `processed_event_ids` when a deterministic retry window is required.

## Status semantics

- `unknown` means no answer evidence has been returned.
- `novice`, `developing`, and `proficient` are categorical states derived by the existing student model.
- `mastery_score` and confidence are optional. Do not invent them from a dashboard or unreturned click.
- `passed` requires a chapter assessment score strictly above its threshold. The maintainer default is 85/100.
- An explicit chapter skip is a plan decision. It does not set `passed`.
- `pending_answers` preserves a returned submission awaiting grading. A graded event removes it.

Old workspaces remain compatible with the existing Python state files. The v1 event snapshot is an additive handoff format. It does not migrate or rewrite a user's workspace by itself.
