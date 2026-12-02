# Claude guide

Checked against Anthropic's public documentation on December 1, 2026. Native chat interaction, file, and Skill availability depends on the account and settings.

## Start without installation

Start a Claude conversation, attach course materials, and paste the one-minute prompt in the README. Ask for one module at a time and request a compact state snapshot before the session ends.

Use the native chat interaction exposed by the current Claude host when it can present choices or collect input. RecallForge's model-side mastery changes only after an answer or event returns to the conversation.

## Install RecallForge

Claude Skills are available on supported plans when code execution and file creation are enabled. Use Claude's Customize > Skills surface to upload the RecallForge Skill package. If that surface is unavailable, paste the ordinary Chat prompt and attach files. Keep the same question ids, paper version, and event envelope across the native chat and text paths.

The included adapter describes how a host can render cards, quizzes, and exam workspaces through its native chat surface. The repository does not contain a Claude UI runtime or a live Claude integration. The remote host flow remains unverified until tested in a current Claude session.

## Session handoff

Have a component return a structured event block or ask the learner to copy its result into the conversation. Never infer mastery from a control state that the model did not receive. Use the compact state template for a later conversation and retain only source ids and the evidence needed to resume.

## External verification checklist

1. Install and invoke the Skill in the supported account.
2. Run the text and multimodal self-tests with supplied material.
3. Create a short interactive quiz and verify answer return for choice, numeric, and written response.
4. Flip a card, rate it, and confirm the event and suggested review date.
5. Submit an exam and verify delayed feedback before and after hand-in.
6. Export the state snapshot and restore it in a later conversation.
7. Inspect desktop and mobile layout, keyboard operation, and light/dark appearance.

## Official references

- [What are Claude Skills?](https://support.claude.com/en/articles/12512176-what-are-skills)
- [Use Skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
