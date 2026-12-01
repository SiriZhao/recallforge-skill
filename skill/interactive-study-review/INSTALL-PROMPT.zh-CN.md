# 让 Agent 帮你安装

把下面提示词复制到你希望安装 Skill 的 Agent 客户端中。Agent 需要能读取本地文件，或能访问 GitHub 仓库。

```text
请帮我安装 RecallForge 的通用互动学习 Skill。

Skill 源目录：
https://github.com/SiriZhao/recallforge-skill/tree/main/skill/interactive-study-review

请先确认你当前运行在哪个 Agent 客户端，并查阅该客户端自己的 Skill 安装规则。然后把整个 interactive-study-review 目录（包括 SKILL.md、参考文件、templates 和提示词）安装到我的用户级 Skill 目录，保留目录结构，不覆盖其他 Skill。

完成后请检查 SKILL.md 的名称和 frontmatter，列出实际写入的文件，并告诉我是否需要新开对话才能调用。若你无法访问这个仓库或无法写入 Skill 目录，请明确指出缺少的访问能力和可行的手动步骤，不要声称已安装成功。
```

如果 Agent 只能看到公开网页，无法直接写本机文件，可先下载仓库 ZIP 并解压，再把解压后的目录作为本地文件提供给 Agent。
