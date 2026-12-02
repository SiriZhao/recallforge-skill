# Claude 使用指南

本指南于 2026 年 12 月 1 日按 Anthropic 公开文档核对。原生聊天交互、文件和 Skill 的可用性取决于账号和设置。

## 免安装开始

在 Claude 中开始普通对话，上传课程资料，并粘贴 README 的一分钟启动指令。要求一次只学习一个模块，会话结束时保存紧凑状态快照。

当前 Claude 宿主开放选择或输入能力时，RecallForge 优先请求其原生聊天交互。只有答案或事件回到对话后，RecallForge 模型侧掌握度才更新。

## 安装 RecallForge

启用代码执行和文件创建后，受支持的 Claude 方案可使用 Skills。账号提供该功能时，可从 Customize > Skills 上传 RecallForge Skill。否则可直接粘贴普通 Chat 启动指令并上传资料。

本项目包含宿主适配说明和本地协议测试，没有内置 Claude UI 运行环境或远程 Claude 集成。远程宿主流程须在实际账号里验证后才能标记通过。

## 会话交接

让原生聊天交互返回结构化事件，或请学习者将结果复制到对话。模型没有收到事件时，不得根据控件状态更新掌握度。新对话使用紧凑状态快照继续学习。

## 远程验收

1. 在支持的账号中安装并调用 Skill。
2. 使用示例资料运行文本和多模态自测。
3. 创建短测，使用宿主原生聊天交互提交单选、数值和简答题，确认事件返回对话。
4. 翻卡并评价，确认结果回传。
5. 交卷前检查是否隐藏答案，交卷后再验证统一批改。
6. 导出状态快照并在后续会话恢复。
7. 检查桌面、移动布局和键盘操作。

## 官方资料

- [Claude Skills 简介](https://support.claude.com/en/articles/12512176-what-are-skills)
- [在 Claude 中使用 Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
