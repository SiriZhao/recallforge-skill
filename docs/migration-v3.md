# Migration to RecallForge v3

RecallForge v3 merges the old standalone `interactive-study-review` instructions into the `recallforge` Skill. The shared source is `skill/recallforge/` and the Plugin Skill is generated from it at build time.

## Skill users

1. Install the v3 `recallforge` Skill package.
2. Remove the former `interactive-study-review` Skill folder from the host after confirming v3 is loaded.
3. Start a new conversation and use `$recallforge self-test` or begin with a course and supplied material.
4. Paste the v1 state snapshot to resume state that was previously tracked in a chat. Keep any course files available to the new host.

## Python workspace users

Existing course workspace files remain readable by the current Python modules. v3 adds event snapshots as an optional handoff format. The new event reducer does not rewrite existing workspace data. Back up a workspace before running any migration or custom script that writes to it.

## Behavior changes

- There is one official Skill name, `recallforge`.
- The maintainer default requires a chapter assessment score strictly above 85/100. Users can override the threshold or gate through a profile.
- A UI click updates model-side state only after its value returns as an event or submitted answer.
- Real past questions stay in a separate exam workspace. Daily examples and variations are original.
- ChatGPT and Claude native interaction claims are conditional on current account, host, and returned-state behavior.
