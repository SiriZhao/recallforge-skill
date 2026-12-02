# RecallForge

RecallForge 是一个面向全学科的交互式、自适应、多模态 AI 学习与复习系统。它把具备相应能力的 AI 宿主变成结构化学习环境，先检查课程资料，再按模块教学，收集真实答案，诊断错误，安排复测，并支持延迟反馈的模拟考试。

核心产品是由宿主执行的 Agent Skill。可选 Python 工具链提供确定性的资料处理、本地状态、评分辅助、事件回放、卡片导出和开发者接口。普通学生可以在普通 Chat 中直接使用，不需要安装 Python、OCR 或配置 API Key。

[English](README.md) · [v3.0.0 Releases](https://github.com/SiriZhao/recallforge-skill/releases) · [Issues](https://github.com/SiriZhao/recallforge-skill/issues)

## 学习者得到什么

- 检查 PDF、扫描件、课件、文档、图片、表格、公式、笔记和考试资料的来源与可读性。
- 根据真实资料建立知识地图，不先输出一篇泛泛的长总结。
- 先主动回忆，再进行短讲解、原创练习、过程评分和自适应推进。
- 滚动错题本，包含错因、原创变式和后续复测。
- 只根据真实答题记录生成学习进度面板。
- 概念、公式、易混淆点、时间线和错题卡片，支持 TSV 导出。
- 100 分制原创章节综合测验，默认必须严格超过 85 分才通过。
- 固定试卷版本、延迟反馈和真题严格隔离的模拟考试工作区。
- 紧凑状态快照和事件 ID，支持跨会话续学和重复提交去重。

## 一分钟开始

在普通 Chat 中粘贴下面的启动指令，并上传教材或课件。

```text
使用 RecallForge。先检查我提供的资料，建立有来源依据的章节和模块地图。
然后一次只教一个模块，使用主动回忆和原创练习。只根据我提交的答案更新状态。
历年真题保留到后期独立模拟考试。宿主能返回交互结果时优先使用交互控件，
否则给我一个紧凑的结构化答题区块。默认使用中文。
```

新会话续学时，粘贴 `skill/recallforge/templates/study-state.md` 中的 JSON 快照，只补充尚未建立索引的资料。

## 安装 Skill

从 [v3.0.0 Release](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) 下载 `recallforge-skill-v3.0.0.zip`，解压后将 `recallforge` 文件夹复制到宿主的用户 Skill 目录。压缩包包含安装脚本和渐进式参考文件。

可移植源码唯一入口是 `skill/recallforge/`。Plugin 压缩包在发行构建时从该目录生成。旧版独立的 `interactive-study-review` 已并入 RecallForge v3。升级时安装 v3 后删除旧目录即可。

## 交互式学习协议

RecallForge 使用与宿主无关的小型事件协议。Python 事件归约器支持 `QuestionPresented`、`AnswerSelected`、`AnswerSubmitted`、`AnswerGraded`、`HintRequested`、`CardFlipped`、`CardRated`、`QuizCompleted`、`ExamSubmitted`、`MistakeRecorded`、`ReviewScheduled`、`MasteryUpdated` 和 `ChapterPassed`。

每个事件都带有 `session_id`、唯一 `event_id`、时间、模式和结构化 payload。重复的事件 ID 会被忽略，宿主可以安全重试提交。宿主如果能显示控件却不能把结果传回模型，RecallForge 不会更新掌握度，而是输出可复制的文本事件。

### 组件行为

| 组件 | 交互行为 | 文本降级 |
| --- | --- | --- |
| Quiz Engine | 单选、多选、判断、填空、数值、计算、简答、代码、排序、匹配、材料分析、综合题 | 编号作答或结构化提交 |
| Flashcard Engine | 翻转、熟练度反馈、下一张、待复习队列、错题卡、TSV 导出 | 正面、答案、评分区块 |
| Learning Dashboard | 章节/模块、题量、正确率、分数、掌握度、错题和下一步 | 紧凑进度表 |
| Wrongbook | 筛选、诊断、复测、原创变式、历史结果 | 按知识点和错因输入命令 |
| Exam Workspace | 固定版本、分值、导航、标记待检查、交卷、延迟批改 | 编号试卷和最终交卷区块 |

本地协议测试位于 `tests/test_interaction_protocol.py`。原生 UI 是否可用会单独记录在 `verification/host-verification.json`，不会用静态文件检查冒充真实宿主验证。

仓库不包含独立学习网页。Skill 会请求当前 AI 宿主提供的原生聊天交互能力，只有宿主把学习者结果返回给模型后，才会提交结构化学习事件。

## 宿主支持情况

| 宿主 | Skill 与文本路径 | 原生交互路径 | 当前仓库证据 |
| --- | --- | --- | --- |
| ChatGPT | 支持 Skill 或普通 Chat | 使用当前账号和工作区实际返回状态的原生 Chat 控件 | Skill 与降级路径已本地验证，远程账号未验证 |
| Claude | 支持 Skill 或普通 Chat | 使用当前宿主实际开放的原生聊天交互 | 适配协议与降级路径已本地验证，远程宿主尚未验证 |
| Codex 与其他 Agent Skill 宿主 | 宿主支持发现或手动加载时可用 | 由能力报告决定 | 本地包和协议已验证 |
| 其他 AI 平台 | 通用适配器和文本降级 | 先提供能力报告再声明支持 | 尚未验证 |

能力状态明确区分 `confirmed`、`available_locally`、`not_verified`、`unsupported` 和 `requires_authorization`。

## 默认学习策略

`skill/recallforge/profiles/default.json` 是官方 `RecallForge Default` 配置，保留维护者在生物统计与试验设计等课程中验证过的学习习惯。

资料审查 → 知识地图 → 章节/模块教学 → 原创专项训练 → 批改与诊断 → 错题滚动复测 → 原创章节综合测验 → 跨章节复习 → 期末模拟考试。

默认使用中文、短讲解、先练后讲、原创日常题、计算题与主观题过程评分、严格超过 85 分的章节门槛、允许跳过但保留补救任务，并将真题限制在独立模拟考试中。`sprint.json`、`deep.json` 和用户 JSON 覆盖也可使用。

## 学科适配

Skill 会根据真实学习任务选择适配层，不会把所有学科强行转成选择题。

- 数学、统计和理工科保留公式、假设、单位、中间步骤和数值容差。
- 计算机支持代码阅读、Debug、伪代码、复杂度和宿主实际提供的执行验证。
- 历史、政治和哲学使用时间线、概念辨析、因果链、材料边界和论述题。
- 生物、农学、化学和实验课程保留变量、对照、步骤、图像、结构式和证据边界。
- 语言学习和自定义学科可以定义自己的题型与评分规则。

## 可选 Python 工具链

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python -m pytest
```

工具链分为 ingestion、knowledge、student、tutor、planner、state、reporting、i18n、benchmark、CLI 和 `interaction`。可选依赖覆盖 PDF、PPTX、DOCX、图片和 OCR。核心包不需要经纪商、API Key 或远程模型。

## 开发结构

```text
skill/recallforge/       可移植 Skill 与渐进式参考文件
recallforge/             可选确定性 Python 引擎
schemas/                 状态、事件、配置、题目和宿主能力 Schema
scripts/                 可复现构建、安装和验证工具
recallforge-plugin/      仅保留 Plugin Manifest 与品牌资源
tests/                   单元、集成、行为、发行和协议测试
verification/            本地与外部宿主证据记录
```

## 验收

本地验收覆盖 Python 测试、Schema 加载、配置规则、85 分边界、事件回放与幂等、考试交卷状态、卡片导出、资料处理、Skill 结构、Plugin 暂存构建、校验和以及 clean-room 包测试。

```powershell
python scripts/build_release.py
python scripts/validate_release_gate.py
```

ChatGPT 和 Claude 的远程 UI、设备布局及回调传递属于外部验收。没有真实宿主会话证据前，仓库会明确标记为尚待验证。

## 协议与贡献

RecallForge 使用 MIT License。开发前阅读 [CONTRIBUTING.md](CONTRIBUTING.md)、[SECURITY.md](SECURITY.md) 和 `docs/` 下的开发指南。欢迎提交学科适配器、宿主能力报告、行为测试资料和文档改进。
