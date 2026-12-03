![RecallForge｜让 AI 成为你的交互式学习与复习助手](assets/brand/recallforge-banner.svg)

> **RecallForge**：让 AI 成为你的交互式学习与复习助手。
>
> [English](README.en.md) · [版本下载](https://github.com/SiriZhao/recallforge-skill/releases) · [MIT License](LICENSE)

## 开始学习

```text
请使用 RecallForge 带我学习这门课程。先分析我上传的资料，建立知识地图，然后按模块讲解、原创刷题、评分和错题复测。优先使用当前聊天环境提供的原生交互组件，并根据我的真实作答调整学习进度。

科目：
考试时间：
复习目标：
每天可用时间：
语言（默认简体中文）：
```
# RecallForge

[English](README.md) · [版本下载](https://github.com/SiriZhao/recallforge-skill/releases) · [反馈问题](https://github.com/SiriZhao/recallforge-skill/issues/new/choose)

RecallForge 是面向 AI 聊天的开源学习 Skill。提供课程资料和学习目标后，它会先梳理课程结构，再一次带你学一个小模块，用原创题检验理解，根据你实际提交的答案安排复测。

**Skill（技能）**是一套 AI 助手可以加载的指令和配套文件。你可以先在普通聊天里试用。安装后，兼容的 AI 助手可以按需读取学习配置、评分规则和学科指南。这两种方式都无需安装 Python 或另配 API 密钥。

## 从这里开始

| 你的目标 | 从哪里开始 |
| --- | --- |
| 手机上或电脑上立即试用 | 复制[免安装试用](#免安装试用)提示词 |
| 让 AI 帮你安装 | 把[代装提示词](#让-ai-帮你安装)发给 Codex 或有文件权限的 AI Agent |
| 自己安装 | 找到对应平台的[手动安装](#手动安装)步骤 |
| 调整节奏、语言、题型或评分 | 查看[按你的习惯定制](#按你的习惯定制) |
| 参与开源或扩展功能 | 查看[开源贡献与开发](#开源贡献与开发) |

## 免安装试用

1. 在 ChatGPT 或 Claude 开一个新对话。有教学大纲、课件或教材时，先附上一份小文件。如果也上传了真题，单独注明哪些文件是真题。
2. 复制下方指令，替换科目、可用时间和语言。手边没有文件时，告诉 AI 想学什么、目前会多少。
3. 回答第一题，看看 AI 是否解释了你的解题过程。随时可以要提示、改节奏，或导出快照后暂停。

```text
请按 RecallForge 的流程带我学习。我有 30 分钟，想掌握单因素方差分析。
用中文教学，保留必要的英文统计术语。
先检查附件，说明每份资料的用途以及有哪些部分读不到。
如果没有附件，请用原创示例，并明确标注。
先给简短知识地图，只讲一个小模块，紧接着出一道原创题。
当前聊天能用原生控件回传答案时就用控件，否则让我简短回复。
按解题过程给部分分，指出第一个错误，再给我一道原创变式。
真实历年题及其答案留到我明确启动对应的模拟考试时使用。
只根据我提交的答案更新学习进度。
```

想用公开资料先试一遍，可打开[随包附带的迷你课程](skill/recallforge/assets/self-test/mini-course.md)。

## 安装并加载 Skill

### 选对安装包

| 文件或目录 | 用途 |
| --- | --- |
| `recallforge-skill-v<版本号>.zip` | 向支持 Skills 的宿主上传，或解压后复制完整 Skill 目录 |
| `recallforge-plugin-v<版本号>.zip` | 给有兼容 Codex Plugin 导入入口的宿主使用 |
| 仓库的 `skill/recallforge/` | 从源码试用或开发 v3 候选版 |

版本号以 Releases 页面为准。本指南对应 v3 候选版。如果 Releases 里还没有 v3 ZIP，请在 GitHub 切换到 `codex/recallforge-v3.0.0` 分支，点击 **Code → Download ZIP**，下载并解压。找到 `skill/recallforge/`，这就是完整 Skill 文件夹。宿主要求上传 ZIP 时，单独压缩这个文件夹，确认压缩包内有 `recallforge/SKILL.md` 及其同级子目录。Plugin ZIP 可按文末的开发步骤生成。[版本下载](https://github.com/SiriZhao/recallforge-skill/releases)

### 让 AI 帮你安装

把下面这段发给 Codex，或有网络与本机文件权限的其他 Agent。希望所有项目都能用就选用户级安装，只想当前项目使用就把指令中的“用户级”改成“当前项目级”。

```text
请从 https://github.com/SiriZhao/recallforge-skill 给我当前的 AI Agent
安装 RecallForge v3，使用用户级安装。
优先用官方 v3 Skill ZIP。如果尚未发布，就使用
codex/recallforge-v3.0.0 分支里的 skill/recallforge，并告诉我提交号。

先确定当前宿主支持的 Skill 安装位置。安装整个 recallforge 文件夹，
包含 SKILL.md、workflows、references、profiles 和 adapters。
如已有 RecallForge，请报出原位置，备份后再替换。
保留我的学习资料、快照和其他 Skill。
核对最终 SKILL.md 路径及文件头中的 name: recallforge。
告诉我如何开启新会话、调用已安装的 Skill 并运行 self-test。
如果你无权访问本机，或当前宿主需要手动点上传，请给我对应安装包与
逐步点击路径，并明确指出还差哪一步。
```

### 手动安装

**ChatGPT（当前账号或工作区提供 Skills 上传时）**

1. 下载或按上文准备 **Skill ZIP**。上传时保留压缩包格式。
2. 从 ChatGPT 侧栏依次打开 **插件 → 技能 → 添加 → 从电脑上传**，选择 ZIP 并等待扫描完成。找不到技能标签页或上传选项时，直接使用上面的免安装提示词。
3. 新开对话，发送 `请使用已安装的 RecallForge Skill 并运行 self-test。` 开始正式学习前，检查已安装技能列表及返回的自测结果。[ChatGPT 指南](docs/chatgpt.zh-CN.md) · [OpenAI Skills 文档](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

**Claude（支持自定义 Skills 时）**

1. 在 Claude 找到 **Customize → Skills**。如果界面要求开启代码执行与文件创建功能，请在账号设置中开启，或联系工作区管理员。
2. 上传 **Skill ZIP**，启用 RecallForge。新开对话，发送 `请使用已安装的 RecallForge Skill 并运行 self-test。`
3. 如果当前环境没有自定义 Skills，复制免安装提示词即可试用。[Claude 指南](docs/claude.zh-CN.md) · [Claude Skills 文档](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

**Windows、macOS 或 Linux 上的 Codex**

1. 解压安装包，找到直接包含 `SKILL.md` 的 `recallforge` 文件夹，里面应还有 `workflows/`、`profiles/` 等子目录。
2. 把整个文件夹复制到下列位置之一。如找不到对应的父目录，可以创建。
   - Windows 用户级。在文件资源管理器地址栏粘贴 `%USERPROFILE%\.agents\skills`，按回车。
   - macOS 或 Linux 用户级。前往 `~/.agents/skills`。在 macOS 的 Finder 中可按 **Shift–Command–G** 后粘贴路径。
   - 项目级。复制到 `<你的项目>/.agents/skills`，然后从该项目打开 Codex。
3. 确认最终层级是 `.agents/skills/recallforge/SKILL.md`。如果解压带来一层外包装目录，复制里面真正的 `recallforge` 文件夹。
4. 新开会话，发送 `$recallforge self-test`。如果界面有技能选择器，也可以从中选 RecallForge。完整自测成功会返回 `Status: READY`。[Codex 指南](docs/codex.zh-CN.md) · [OpenAI Agent Skills 文档](https://developers.openai.com/codex/skills)

**Claude Code、其他 Agent 与 Plugin 安装**

- Claude Code 用户可以把完整文件夹放到 `~/.claude/skills/recallforge/` 或项目的 `.claude/skills/recallforge/`。新开会话，输入 `/recallforge self-test`，也可以直接请 Claude 使用 RecallForge。[Claude Code Skills 文档](https://code.claude.com/docs/en/skills)
- 其他兼容 Agent Skills 的宿主请用其支持的安装目录和调用方式。有文件访问权限但需要手动加载时，请 AI 先读 `skill/recallforge/SKILL.md`，再按当前任务加载它引用的文件。[兼容宿主](docs/compatible-hosts.md)
- 如果宿主支持导入兼容的 Codex Plugin，在 Plugin 管理入口按宿主要求选生成的 Plugin ZIP 或解压目录，安装后检查其中是否列出 RecallForge Skill。看不到兼容导入入口时，安装独立 Skill。[Plugin 源码](recallforge-plugin)

### 验证、更新与卸载

- 调用失败时，检查最终路径、宿主已安装技能列表，以及新会话是否从正确项目打开。自测找不到示例资料时，重新复制完整 Skill 文件夹。
- 升级前导出学习快照并备份自定义文件。替换或重新上传 RecallForge。确认新版能加载后，若列表还有旧的 `interactive-study-review`，可以停用它。[迁移指南](docs/migration-v3.md)
- 卸载时，通过 Skills 或 Plugin 管理器移除，或只删安装位置里的 `recallforge` 目录。把以后还要用的学习快照留在自己的资料目录。[故障排查](docs/troubleshooting.md)

## 开始一轮学习

| 你可以这样说 | 接下来会发生什么 |
| --- | --- |
| “根据课件建立知识地图，从第一个模块教我。” | 先按资料组织结构，讲一小块，然后马上练。 |
| “分析我的错题，给我新的计算题。” | 找出薄弱环节，再用变式题验证能否独立解决。 |
| “用五张卡片抽查我，并记录熟练度。” | 先回忆再揭晓，根据你提交的评价安排复习。 |
| “开始一套原创章节考试。” | 固定试题与分值，交卷后再统一评分。 |
| “两天后有三门考试，帮我安排复习。” | 根据考试时间、薄弱点和可用时段安排优先级。 |
| “先到这里，导出精简学习快照。” | 保存课程位置、成绩、错题、待复测任务和来源索引。 |

宿主提供原生选项或输入控件，并能回传作答时，可直接在聊天里操作。也可回复 `Q1 B`、`Q2 A,C` 或 `Q3 12.6，过程如下……`。点击后没有回传时，在聊天中发送答案。换会话续学时，粘贴快照并重新附上新会话需要读取的资料。[交互学习指南](docs/interactive-learning.zh-CN.md) · [状态协议](docs/state-protocol.zh-CN.md)

RecallForge 会保留资料出处，并指出缺页或无法识别的内容。宿主接受相应格式时，可上传 PDF、课件、笔记、扫描件或图表。也可以直接粘贴短摘录并注明页码。[资料处理](docs/materials.zh-CN.md)

## 按你的习惯定制

### 直接在对话里调整

```text
用冲刺配置。中文讲解，保留英文专业术语。
我有 45 分钟，每轮出两道计算题或简答题。
按正确的解题步骤给部分分，提交后再展示评分细则。
先跳过第 2 章，并在计划里留一项补救任务。
导出下一份学习快照时，保留这些设置。
```

| 配置 | 适用情况 |
| --- | --- |
| **RecallForge Default（默认）** | 按章节复习，短讲解、主动回忆、原创训练和滚动复测。原创章节考试严格高于 85 分才通过。 |
| **Sprint（冲刺）** | 考前优先复习高价值考点。 |
| **Deep（深度学习）** | 给讲解、推导和举一反三留更多时间。 |

### 保存可复用的配置

告诉 Skill 以哪套配置为基础，附上你要覆盖的 JSON 设置，并请它复述生效设置。把这份小文件与学习快照一起保留，下门课可以继续用。

```json
{
  "language": "en-US",
  "target_score": 92,
  "questions_per_round": 2,
  "chapter_pass_threshold": 90,
  "strict_chapter_gate": true,
  "teaching_detail": "full"
}
```

按上面的配置，章节得分需要严格高于 90 才通过。自定义评分时，可以给出每一步的分值、错误怎样扣分、何时展示反馈。适配新学科时，可以从代表性题目、参考资料、可接受的答案形式及评分标准入手。开发者也可以扩展源码中的学科适配器或宿主能力声明。[学习配置](docs/learning-profiles.zh-CN.md) · [配置 Schema](schemas/profile.schema.json) · [学科适配](docs/subject-adapters.zh-CN.md) · [宿主适配](docs/compatible-hosts.md)

## 平台能力与验证状态

| 宿主 | 使用入口 | 原生交互证据 |
| --- | --- | --- |
| ChatGPT | 普通聊天提示词，或使用账号提供的 Skills 上传入口 | 原生控件与答案回传待真实宿主验收 |
| Claude | 普通聊天提示词，或使用账号提供的自定义 Skills | 原生控件与答案回传待真实宿主验收 |
| Codex、Claude Code 及兼容 Agent | 自动发现或按文件加载 Skill | 控件取决于当前宿主 |
| 其他 AI 聊天产品 | 复制学习提示词 | 普通聊天文本可作为通用降级路径 |

本地自动化覆盖评分、考试状态、事件回放与安装包完整性。聊天界面由宿主提供，实际收到作答或事件后才更新进度。欢迎用可复制的验收指令，在自己的账号与设备上记录实际结果。[宿主验收指南](docs/manual-verification.zh-CN.md) · [验证记录](verification/host-verification.json)

## RecallForge 如何实现

宿主根据 `SKILL.md` 的名称和描述发现技能。用户提出学习、复习或模拟考试请求后，RecallForge 选择工作流，再按需读取评分规则、学习配置和学科指南。一轮简短的卡片复习只需要相关模块。

| 层次 | 技术与实现形式 | 修改入口 |
| --- | --- | --- |
| 技能与教学规则 | Markdown、YAML 前置元数据、JSON 学习配置 | `skill/recallforge/SKILL.md` 及其下的 `workflows/`、`references/`、`profiles/`、`adapters/` |
| 对话交互 | 宿主能力声明、面向学习者的出题请求、带版本号的学习事件 | `schemas/` 与 `recallforge/interaction/` |
| 可选本地工具链 | Python 3.10+、argparse 命令行、setuptools 打包 | `recallforge/` 与 `pyproject.toml` |
| 可选资料解析 | pypdf、PyMuPDF、python-pptx、python-docx、Pillow、pytesseract | `recallforge/ingestion/` |
| 质量与打包 | pytest、jsonschema、GitHub Actions、PowerShell 和 Shell 安装脚本、ZIP 和 TAR.GZ 构建及 SHA256 | `tests/`、`scripts/`、`.github/workflows/` |

出题请求携带题干、适用的选项、分值、会话 ID 和题目 ID。宿主负责呈现聊天界面。作答回传后，系统依据评分标准批改，并使用相应事件更新进度或安排复测。正式考试的答案由评分侧保管，交卷后才用于反馈。Python 工具链为本地集成提供确定性的事件重放与状态快照。只安装 Skill 也可以在聊天中完成同一套学习流程。

```mermaid
flowchart LR
    A[资料与学习目标] --> B[Skill 选择工作流与配置]
    B --> C[宿主呈现题目]
    C --> D[学习者提交答案]
    D --> E[批改与诊断]
    E --> F[更新进度并安排复测]
    F --> B
```

### 按贡献类型找到入口

- **改教学流程。** 从一份工作流入手，用原创材料附一段能看出修改前后差异的学习对话。
- **新增配置或学科适配。** 提供一份小示例，写清题目、可接受的答案形式与过程分。适用时用配置 Schema 检查 JSON。
- **新增宿主适配。** 记录实际支持的原生控件和回传路径，分别验证真实提交与文本降级，并提供脱敏证据、日期、模型和宿主界面。
- **修改协议或 Python。** 跑相关测试并确认旧快照还能恢复。涉及事件字段时检查序列化、重放和重复投递。

[架构指南（英文）](docs/architecture.md) · [状态协议](docs/state-protocol.zh-CN.md) · [问题追踪](https://github.com/SiriZhao/recallforge-skill/issues)

## 开源贡献与开发

欢迎报告可复现的学习流程问题、完善任一语言的 README 并同步译文、分享原创示例，或提交带平台、账号方案和脱敏证据的宿主验收结果。请把私有课件、密钥和个人学习快照留在本地。

1. Fork 仓库，把自己的副本克隆到本机，以 Issue 或 PR 指定的基线建立一个专注于本次改动的分支。
2. 学习指令改 `skill/recallforge/`，可选 Python 工具改 `recallforge/`，数据协议看 `schemas/`。发行脚本从同一 Skill 源码生成 Plugin 内容。
3. 跑相关检查，再开 PR。写清楚学习者会感受到什么变化、你跑过哪些验证，以及哪些宿主行为仍待实测。

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python scripts/build_release.py
python scripts/validate_release_gate.py
python -m pytest
```

构建会在 `dist/` 下生成 Skill、Plugin 和校验文件。重新构建前，请备份自己放在此目录的文件。Python 工具支持本地资料处理、评分和状态回放。运行 `python -m recallforge --help` 可查看命令。

[贡献指南](CONTRIBUTING.md) · [工程架构](docs/architecture.md) · [文档索引](docs/README.zh-CN.md) · [安全问题报告](SECURITY.md) · [MIT 许可证](LICENSE)

