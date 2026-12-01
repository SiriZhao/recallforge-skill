# Agent install prompt

```text
Please install RecallForge Interactive Study for me.

Source: https://github.com/SiriZhao/recallforge-skill/tree/main/skill/interactive-study-review

First identify the Agent client you are running in and check that client's own Skill installation instructions. Then install the complete interactive-study-review directory, including SKILL.md, reference files, templates, and prompts, into my user-level Skill directory. Preserve its folder structure and do not overwrite other Skills.

Afterward, check the SKILL.md name and frontmatter, list the files you actually wrote, and tell me whether I need to start a new conversation before calling it. If you cannot access the repository or write to the Skill directory, explain the missing capability and give manual steps. Do not claim installation succeeded unless you completed it.
```

If the Agent cannot access GitHub or local files, download and extract the repository ZIP first, then provide the `skill/interactive-study-review` folder to it.
