# Interactive Study installation and use

## Recommended method

In an Agent client that supports Skills and local file access, copy the [Agent install prompt](interactive-study-install-prompt.md) and ask your current Agent to follow its own client-specific installation rules. The prompt asks the Agent to identify its client, copy the complete Skill folder, preserve the structure, check `SKILL.md`, and report honestly whether installation succeeded.

The Skill source is `skill/interactive-study-review/` in this repository. If your Agent cannot access GitHub, download and extract the repository ZIP, or download the standalone archive and provide the complete folder to your Agent.

## Install manually in Codex

Copy the complete `skill/interactive-study-review/` folder into the user-level directory:

- Windows: `%USERPROFILE%\.agents\skills\interactive-study-review\`
- macOS/Linux: `~/.agents/skills/interactive-study-review/`

For project-level installation, use `.agents/skills/interactive-study-review/` inside the project. Start a new conversation and explicitly enter `Use the interactive-study-review Skill`. Discovery and invocation may depend on the client version and settings.

## Other Agent clients

User-level Skill paths and discovery timing vary by client. Give the install prompt to your current Agent and ask it to check the installation rules for that client. Do not assume one client's paths work in every client.

## Regular Chat

If your Chat interface cannot install local Skills, copy the Skill instructions into the conversation or paste the start block from `CHAT-START.md`. At the end of a conversation, copy the new state snapshot into the next one.

The regular Chat path depends on user-pasted instructions and snapshots. It is not an installed Agent Skill and does not provide automatic storage, reminders, or loading.

## Minimum study prompt

```text
Use the RecallForge Interactive Study workflow to help me learn.
Subject: [subject]   Goal: [learn from scratch / review a chapter / exam sprint / focus on mistakes]
Inspect the materials and give me a short diagnostic. Work through one small
module at a time, then let me answer and retest. Use original daily questions,
award partial credit against stated criteria, and provide a copyable state snapshot.
```
