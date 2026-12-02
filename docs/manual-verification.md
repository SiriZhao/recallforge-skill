# RecallForge v3 host verification

Local package and protocol tests do not prove behavior in ChatGPT, Claude, or another remote host. Verify each host in a fresh account session and record the plan/workspace, surface, model, date, installation method, and returned result.

## ChatGPT

1. Confirm Intelligent UI appears in Chat for the selected account and model.
2. Install the Skill package only when the Skills surface is available to that workspace. Otherwise use the ordinary Chat prompt.
3. Run the text self-test and the multimodal self-test with the bundled sample.
4. Submit a choice, numeric answer, and written answer. Confirm the answer is present in the conversation or returned event before progress changes.
5. Rate a flashcard and inspect the returned rating and due date.
6. Submit an exam. Confirm there is no score or answer feedback before hand-in.
7. Copy the state snapshot into a new conversation and verify that the course, module, mastery, wrongbook, and review queue restore.
8. Repeat the interaction checks in mobile layout and both themes where available.

Record when native chat interaction is unavailable because of the selected surface, account, model, plan, or workspace setting.

## Claude

1. Confirm Skills and native chat interaction are enabled for the account and workspace.
2. Install RecallForge or use the ordinary Chat prompt.
3. Run the text self-test and the multimodal self-test with the bundled sample.
4. Start a short quiz through the host's native chat interaction. Submit a choice, numeric answer, and written answer, and verify the event returns to the conversation.
5. Flip and rate a card. Confirm the returned result changes the queue after import.
6. Submit an exam and verify delayed feedback.
7. Export or copy a snapshot and restore it in a later conversation.
8. Repeat layout and keyboard checks on desktop and mobile.

## Evidence record

Copy `verification/host-verification-template.json`. Replace each `not_verified` value only after that step runs. Attach short, sanitized evidence with no private course files, local paths, account identifiers, or answer keys. Keep the real filled record local unless it is sanitized for public release.

## Result definitions

- `automated_pass` means a deterministic local test or build passed.
- `external_host_pass` means the named remote host was operated and its actual interaction result was observed.
- `not_verified` means no evidence for that environment is available.

The checked-in `verification/host-verification.json` is the v3 candidate status. It does not contain a ChatGPT or Claude host pass.
