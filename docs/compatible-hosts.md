# Host compatibility

RecallForge separates platform features documented by the vendor from host sessions actually tested against this release. The source Skill and event protocol are validated locally. Remote UI callback delivery and account-specific Skill installation remain unverified in this repository.

| Host | Vendor-documented surface | RecallForge integration | Candidate verification |
| --- | --- | --- | --- |
| ChatGPT | Intelligent UI in Chat. Skills for eligible Business, Enterprise, Healthcare, and Edu accounts | Prompt path, Skill package, event copy/import | Local package and protocol validated. Remote account not verified. UI is unavailable in Work, Voice, and the Pro reasoning option according to current docs. See [ChatGPT guide](chatgpt.md). |
| Claude | Native chat interaction and Skills when the current host exposes them | Prompt path, Skill package, event copy/import | Local package and protocol validated. Remote host interaction not verified. See [Claude guide](claude.md). |
| Codex | Agent Skills in supported Codex environments | Portable `skill/recallforge/` folder, Plugin package | Local files and package validated. Remote host session not verified. |
| Other Agent Skill hosts | Varies by product and version | Generic capability profile and structured text fallback | Not verified until a host-specific session is recorded. |

The Plugin is a Skill and branding package. It does not include an MCP server, database, custom UI runtime, or backend. Hosts provide their own native interaction surfaces, and all returned answers use the same event envelope. See [interactive learning](interactive-learning.md) for state rules.

When a host cannot return component state, the learner copies a compact event block into the conversation. Model-side mastery remains unchanged until the submission arrives.
