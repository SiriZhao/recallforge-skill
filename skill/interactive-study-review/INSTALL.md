# 安装与使用

## Agent 客户端安装

这是一个标准 Agent Skill 目录，入口文件是 `SKILL.md`。最简单的方式是先把本仓库下载或克隆到本机，再把 `skill/interactive-study-review` 整个目录复制到当前 Agent 客户端支持的个人或项目 Skill 目录。

Codex 的用户级目录为 Windows `%USERPROFILE%\.agents\skills\interactive-study-review\`，macOS/Linux `~/.agents/skills/interactive-study-review/`。项目级目录为项目中的 `.agents/skills/interactive-study-review/`。其他 Agent 客户端的路径可能不同，让该客户端检查自己的 Skill 安装说明后再复制。

PowerShell 示例：

```powershell
$dest = Join-Path $env:USERPROFILE '.agents\skills\interactive-study-review'
New-Item -ItemType Directory -Force $dest | Out-Null
Copy-Item -Recurse -Force '.\skill\interactive-study-review\*' $dest
```

安装后开始新对话，并显式发送“使用 interactive-study-review Skill”。Skill 是否自动发现取决于客户端的实际能力和设置。不能保证所有 Chat 界面都支持导入或自动加载。

如果希望由 Agent 帮你安装，可复制 [INSTALL-PROMPT.zh-CN.md](INSTALL-PROMPT.zh-CN.md) 中的提示词。

## 普通 Chat 兼容路径

普通 Chat 若不支持安装 Skill，可以复制 [CHAT-START.md](CHAT-START.md) 中的启动块，再粘贴 `templates/study-state.md` 的快照。一次对话结束后复制新的快照到下一次对话。

最小启动块：

```text
请按 interactive-study-review 的规则协助我学习。默认中文，先读取并登记我提供的教材、课件、考试范围和少量真题。真题原题与答案只在独立模拟考试中使用，日常题目全部原创。先做短诊断，再按“讲解—练习—反馈—错题—变式复测—章节综合过关”推进。章节综合卷满分100，必须严格超过85%才进入下一章。不要假定 UI 自动传回答案，也不要声称有跨对话持久化或自动定时。请先等待我提供资料。
```

## 能力边界核实

本 Skill 的交互方式按宿主能力调整：

- 可以交付 Markdown Skill 目录、模板和压缩包。
- 可以在普通聊天中使用文本、编号选项、公式、代码和状态快照。
- 宿主提供原生测验或输入控件时可以优先使用。否则通过普通聊天文本提问和收集答案，Skill 本身不能创建宿主没有提供的控件。
- 练习状态由对话中的明确答案和可复制快照维护。不会依赖未提供的跨对话自动持久化或自动定时能力。

如要在其他客户端使用，可先让该 Agent 读取 Skill 目录并检查其官方安装路径，再要求它安装整个目录和做一次最小验证。
