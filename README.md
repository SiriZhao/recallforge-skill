<p align="center"><img src="assets/brand/recallforge-banner.svg" alt="RecallForge：面向所有科目的 AI 学习与复习" width="100%"></p>

<p align="center"><a href="README.en.md">English</a> · <a href="https://github.com/SiriZhao/recallforge-skill/releases/latest">正式版下载</a> · <a href="#一分钟上手">一分钟上手</a> · <a href="docs/getting-started.zh-CN.md">小白指南</a></p>

# RecallForge

**让 AI 先读懂你的学习资料，再用一问一答带你学会。**

RecallForge 是一套开源 AI 学习与复习 Skill。无论你在学统计、历史、数学、语言、计算机、哲学还是实验课程，都可以把资料交给 Agent，按自己的目标开始学习。不懂编程也能使用。

[![GitHub stars](https://img.shields.io/github/stars/SiriZhao/recallforge-skill?style=social)](https://github.com/SiriZhao/recallforge-skill/stargazers) [![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## 你可以用它做什么

| 学习需要 | RecallForge 会怎么帮你 |
| --- | --- |
| 我有教材和课件，要准备考试 | 检查资料、整理课程结构、主动回忆、找到薄弱点、进行练习和模拟考试 |
| 我刚开始学，不知道从哪里开始 | 从已有资料和基础开始，拆成小模块，边讲边练 |
| 我总在同一类题上出错 | 记录错因，安排相近但原创的变式题和回归复测 |
| 我学的是历史、哲学、语言或实验课 | 练时间线、概念辨析、简答、论证、实验设计和数据解释 |
| 我今天要学一点，之后还要接着学 | 生成可复制的学习状态，放到下一次对话继续 |

项目包含两个可以分别使用的 Skill：

- **RecallForge**：读取 PPT、PDF、扫描件、图片、DOCX、笔记和试卷，围绕实际课程资料开展复习。
- **Interactive Study**：跨学科通用学习流程，支持从零开始、章节复习、考前冲刺、错题专攻、模拟考试和跨对话续学。

## 一分钟上手

### 让 Agent 帮你安装

在 Codex 或其他支持本地文件操作的 Agent 客户端里，粘贴下面提示词：

```text
请从 https://github.com/SiriZhao/recallforge-skill/tree/main/skill/interactive-study-review
安装 RecallForge Interactive Study。先查看你当前 Agent 客户端的 Skill 安装说明，
再把整个目录复制到用户级 Skill 目录。保留目录结构，不覆盖其他 Skill。
完成后检查 SKILL.md，告诉我如何在新对话中调用，并只报告实际完成的步骤。
```

Agent 会按它当前客户端的安装规则确认目录。Codex 用户级路径通常是 Windows `%USERPROFILE%\.agents\skills\interactive-study-review`，macOS/Linux `~/.agents/skills/interactive-study-review`。安装后新开对话并明确调用 Skill。

如果 Agent 不能访问 GitHub 或本地文件，可以[下载通用学习 Skill 压缩包](https://raw.githubusercontent.com/SiriZhao/recallforge-skill/main/dist/interactive-study-review-v1.0.0.zip)，解压后把整个文件夹交给 Agent。其他客户端的手动步骤见[安装指南](docs/interactive-study.zh-CN.md)。

### 不安装也能先试用

在普通 Chat 对话里粘贴：

```text
请按 RecallForge Interactive Study 的规则陪我学习。
科目：[填写科目]　目标：[从零学习 / 章节复习 / 考前冲刺 / 错题专攻]
先看我提供的资料，再做短诊断。一次讲一个小模块，随后让我作答，
再按知识点和评分细则反馈。请记录错因、复测安排和可复制的学习状态。
```

## 适合什么科目

- **统计、数学、物理**：检查条件、公式和中间过程，按步骤给部分分。
- **计算机**：可以提交代码、伪代码和复杂度分析，不会为了省事把主观题变成选择题。
- **历史、哲学、语言**：练时间线、概念、主动回忆、材料简答、写作和翻译。
- **实验与应用课程**：练变量、对照、实验步骤、数据解释和结论边界。

### 南农《生物统计与试验设计》示例流程

先读教材、课件、考试范围和少量真题，提取题型和评分风格。真题原题及答案只用于独立模拟考试，平时讲解、诊断、专项练习、错题复测和章节综合题全部使用原创题。按章节和模块学习，滚动复测错题；章节综合卷满分 100，默认严格超过 85 分才进入下一章，之后加入跨章复习和期末模拟。

## 现在就试一个主题

**计算机**

```text
使用 RecallForge Interactive Study。科目：数据结构。目标：考前冲刺。
我最容易混淆 BFS 和 DFS。先用一道题诊断，再让我解释遍历顺序和复杂度。
```

**历史**

```text
使用 RecallForge Interactive Study。科目：中国近现代史。目标：章节复习。
先让我回忆时间线，再练概念辨析和材料简答。答完后按史实、时间顺序、
论点和材料依据给部分分。
```

**实验课**

```text
使用 RecallForge Interactive Study。科目：植物生理实验。目标：从零学习。
从实验目的开始，带我设计变量、对照和观测方法，最后检查结论是否超出数据。
```

## 资料、答案和评分规则

- 先区分教材、课件、考试范围、教师样题、真题和原创题。打不开的文件会明确说明。
- 真题只进入独立模拟考试。练习和章节综合题使用原创题，不会把原题改几个词冒充新题。
- 答题前隐藏答案。练习可以逐题反馈，模拟考试在交卷前不公布答案或成绩。
- 计算题和简答题按明确评分细则拆分要点并支持部分分。
- 题目 ID、知识点、错因、得分、提示、变式题和下次复测都可以纳入学习状态。
- 章节综合卷默认满分 100，必须**严格高于 85 分**才过关。85 分不通过。

## 适配范围和边界

RecallForge 在宿主提供测验控件时优先使用原生控件；否则使用聊天文本、编号选项、公式、代码或简答输入。普通 Chat 也可通过复制启动提示和状态快照使用。

跨对话进度用可复制快照续接。项目不假定界面自动传回答案，也不承诺所有客户端都能自动加载 Skill、跨对话保存状态或定时提醒。上传资料的处理方式由所选 Agent 和模型提供方的政策决定，请只提供你有权使用的材料。

## 文档与下载

- [小白入门](docs/getting-started.zh-CN.md) · [Codex 安装指南](docs/codex.zh-CN.md)
- [通用学习 Skill 安装指南](docs/interactive-study.zh-CN.md) · [给 Agent 的安装提示词](docs/interactive-study-install-prompt.zh-CN.md)
- [资料指南](docs/materials.zh-CN.md) · [常见问题](docs/faq.md) · [故障排查](docs/troubleshooting.md)
- [Interactive Study Skill 源码](skill/interactive-study-review/SKILL.md) · [状态模板](skill/interactive-study-review/templates/study-state.md)
- [正式版和发行包](https://github.com/SiriZhao/recallforge-skill/releases) · [MIT License](LICENSE)

RecallForge 的正式发行版通过 Release 提供。通用学习模块已随主分支源码和独立压缩包提供。欢迎 Star、提交 Issue 或贡献改进。
