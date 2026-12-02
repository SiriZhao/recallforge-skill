# ChatGPT guide

Checked against OpenAI's public documentation on December 1, 2026. Account plans and workspace settings can change which surfaces are available.

## Start without installation

Start a ChatGPT conversation, attach course files, and paste the one-minute prompt in the README. Ask for one module, one answer at a time, and a copyable state snapshot at the end of the session.

OpenAI documents that Intelligent UI can render visuals, tappable buttons, forms, charts, and interactive experiences in Chat. Use it when it appears in the current conversation. Treat the returned learner answer as evidence only after it appears in the conversation or is submitted as a structured RecallForge event. Keep the exam answer key out of the UI payload until the paper is handed in.

OpenAI's current help article says Intelligent UI works in Chat, not Work or Voice. The GPT-6 Pro reasoning option does not support it. Some components can retain state after refreshing the same thread, while state does not carry across separate threads. Save the RecallForge snapshot when starting a new chat.

## Load RecallForge

ChatGPT Skills are available to eligible Business, Enterprise, Healthcare, and Edu users, subject to workspace settings and product availability. Upload the package from the Skills page when the account offers it. Other accounts can use RecallForge through the prompt and source files in ordinary Chat. Agent Skill folder support depends on the host integration. Do not assume a copied folder will appear in every ChatGPT account.

The RecallForge Plugin archive contains the Skill and branding assets. It does not contain a server or custom UI runtime. The current interactive path uses Chat's available native UI and the versioned event handoff.

## Session handoff

When a control returns a value, include the question id and answer in an `AnswerSubmitted` event. When the UI keeps state locally, copy the result block into the conversation. Save the compact snapshot from `skill/recallforge/templates/study-state.md` for the next chat. A new chat should restore the snapshot and ask only for sources that are still unavailable.

## External verification checklist

Run these checks in the actual account and record the model, plan/workspace, surface, date, and result.

1. Load the Skill and run `$recallforge self-test`.
2. Start a quiz and submit a single choice, a numeric answer, and a written response.
3. Confirm the exact submitted values appear in the conversation before the dashboard changes.
4. Flip and rate one flashcard, then check that the returned rating is in the event block.
5. Start an exam, mark a question, edit an answer, and submit. Confirm no answer or explanation appears before hand-in.
6. Reopen the compact snapshot in a new chat and check course, chapter, wrongbook, and review state.
7. Repeat the display check on a mobile screen and in both color themes.

## Official references

- [Intelligent UI in ChatGPT](https://help.openai.com/en/articles/20001598-intelligent-ui-in-chatgpt)
- [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
