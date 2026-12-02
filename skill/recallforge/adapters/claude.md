# Claude adapter

When the current Claude host exposes native chat interaction, request it for
quizzes, cards, progress, wrongbook review, and exams. Return structured events
through the supported message path before changing model-side mastery. Keep the
same question ids, exam version, and state reducer as the plain-chat path.

Skills require code execution and file creation to be enabled in the account
or workspace. The user can upload the Skill from Claude's Customize > Skills
surface when available.

Status in this repository: the adapter contract and fallback are documented.
Remote native chat interaction, mobile layout, and callback behavior remain
`not_verified` without a current Claude session.
