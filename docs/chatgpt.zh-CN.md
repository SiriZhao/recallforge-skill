# ChatGPT 使用指南

本指南于 2026 年 12 月 1 日按 OpenAI 公开文档核对。账号方案和工作区设置可能改变可用界面。

## 免安装开始

在 ChatGPT 中开始普通对话，上传课程资料，并粘贴 README 的一分钟启动指令。要求一次只学一个模块，一次提交一个答案，并在会话结束时生成紧凑状态快照。

OpenAI 当前文档说明，Chat 中的 Intelligent UI 可以生成可交互体验、按钮、表单和图表。当前对话实际显示时再使用。只有当答案出现在对话中或作为 RecallForge 结构化事件提交后，才能作为学习证据。正式考试交卷前不要把答案密钥放入前端负载。

官方说明当前 Intelligent UI 支持 Chat，不支持 Work 或 Voice，也不支持 GPT-6 Pro reasoning 模式。部分控件状态可在同一对话刷新后保留，但不会带到另一个对话。开启新聊天时粘贴 RecallForge 状态快照。

## 安装 RecallForge

ChatGPT Skills 面向符合条件的 Business、Enterprise、Healthcare 和 Edu 账号，且受工作区设置影响。账号显示 Skills 管理界面时，可从该界面上传 Skill 包。其他账号可以通过普通 Chat 提示词和课程文件使用 RecallForge。不同宿主对 Agent Skill 文件夹的支持各不相同，不要假设复制后所有 ChatGPT 账号都会自动发现。

RecallForge Plugin 包含 Skill 和品牌资源，不包含服务器或自定义 UI 运行环境。当前交互路径使用 Chat 可用的原生 UI 和版本化事件交接。

## 会话交接

控件返回答案时，附带题目 ID 和答案组成 `AnswerSubmitted` 事件。如果 UI 在本地保留状态，请复制结果区块并提交到对话。下个会话使用 `skill/recallforge/templates/study-state.md` 快照。

## 远程验收

1. 在实际账号中加载 Skill 并运行 `$recallforge self-test`。
2. 分别提交单选、数值和简答题，检查答案是否确实返回对话。
3. 翻转卡片并评价，检查事件及下次复习日期。
4. 启动模拟考试并交卷，检查交卷前是否隐藏批改和答案。
5. 在新对话恢复状态快照。
6. 在移动设备和可用的浅色/深色主题重复交互检查。

记录准确的账号方案/工作区、界面、模型、日期和结果。Intelligent UI 不可用时如实记录。

## 官方资料

- [ChatGPT 中的 Intelligent UI](https://help.openai.com/en/articles/20001598-intelligent-ui-in-chatgpt)
- [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
