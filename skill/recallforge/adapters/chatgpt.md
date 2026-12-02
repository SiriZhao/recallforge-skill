# ChatGPT adapter

Use the host's supported Skill discovery, file upload, message input, and
Intelligent UI in Chat when available. Treat a rendered component as
unsubmitted until its result is present in the conversation. If no callback is
available, ask the learner to paste the event block shown by the text fallback.
Intelligent UI is unavailable in Work, Voice, and GPT-6 Pro reasoning according
to current OpenAI documentation. Some UI state can persist on refresh within a
thread. Ask for a compact snapshot when continuing in a new thread.

ChatGPT Skills require an eligible account and workspace setting. The RecallForge
Plugin is a Skill package. It has no custom UI runtime or server.

Status in this repository: the Skill package and local protocol are validated.
The installed Skill, current account callback path, mobile layout, and theme
behavior remain `not_verified` until a current host session is run.
