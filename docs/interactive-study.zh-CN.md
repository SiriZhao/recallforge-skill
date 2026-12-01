# Interactive Study 安装与使用

## 推荐方式

在支持 Agent Skill 和本地文件操作的客户端中，复制 [给 Agent 的安装提示词](interactive-study-install-prompt.zh-CN.md)，让当前 Agent 按自己客户端的安装规则操作。提示词要求 Agent 先确认当前客户端、复制完整目录、保留文件结构、检查 `SKILL.md`，并如实报告是否完成。

Skill 当前位于仓库的 `skill/interactive-study-review/`。如果 Agent 无法访问 GitHub，可以下载仓库 ZIP 并解压，或下载独立压缩包后把整个文件夹提供给 Agent。

## Codex 手动安装

将完整目录 `skill/interactive-study-review/` 复制到以下用户级目录：

- Windows：`%USERPROFILE%\.agents\skills\interactive-study-review\`
- macOS/Linux：`~/.agents/skills/interactive-study-review/`

项目级安装位置为当前项目中的 `.agents/skills/interactive-study-review/`。复制完成后开启新对话，显式输入 `使用 interactive-study-review Skill`。发现与调用行为会受客户端版本和设置影响。

## 其他 Agent 客户端

不同客户端的用户级 Skill 路径和发现时机可能不同。把安装提示词交给当前 Agent，让它查阅自己的安装规则并选择路径。不要假定某个客户端的路径可以用于所有客户端。

## 普通 Chat

如果 Chat 界面没有本地 Skill 安装能力，可以直接复制 Skill 文件中的规则到对话，或粘贴 `CHAT-START.md` 的启动块。每次对话结束后复制新的状态快照到下一次对话。

普通 Chat 兼容方案依赖用户粘贴的指令和快照。它不等同于已安装的 Agent Skill，也不提供自动保存、定时提醒或自动加载。

## 最简学习提示

```text
请按 RecallForge Interactive Study 的规则陪我学习。
科目：[填写科目]　目标：[从零学习 / 章节复习 / 考前冲刺 / 错题专攻]
先检查资料并做短诊断，一次学习一个小模块，再让我作答和复测。
请使用原创日常题、按评分细则给部分分，并给我可复制的状态快照。
```
