# 交互式学习

RecallForge 会在当前 AI 宿主开放相应能力时请求原生聊天交互。Skill 不包含学习网页或独立 UI 运行环境。宿主控件内部的操作只有在答案或事件返回后才会更新模型侧掌握度。

## 组件状态

| 组件 | 状态 | 事件 | 模型更新 |
| --- | --- | --- | --- |
| Quiz | 展示 → 作答 → 提交 → 批改 | `QuestionPresented`、`AnswerSelected`、`AnswerSubmitted`、`AnswerGraded`、`QuizCompleted` | 答案返回后更新题量和得分 |
| Flashcard | 正面 → 翻转 → 评价 → 安排复习 | `CardFlipped`、`CardRated`、`ReviewScheduled` | 根据真实评价更新建议复习间隔和队列 |
| Wrongbook | 记录 → 筛选 → 原创变式 → 复测 → 解决或重新安排 | `MistakeRecorded`、`ReviewScheduled`、`AnswerGraded` | 保留错因、来源、复测历史和当前状态 |
| Exam | 固定 → 作答 → 交卷 → 批改 | `QuestionPresented`、`AnswerSubmitted`、`ExamSubmitted`、`AnswerGraded` | 交卷前锁住反馈，交卷后接收评分 |
| Chapter | 学习 → 测验 → 通过或补救 | `ChapterAssessed`、`ChapterPassed` | 默认必须严格超过 85/100 才通过 |

## 事件结构

每个事件都有唯一 `event_id`、`session_id`、时间、模式和对象型 payload。重试提交时沿用原事件 ID，归约器会忽略已处理事件。同一题的新尝试要使用新的事件 ID。

```json
{
  "event_type": "AnswerGraded",
  "event_id": "evt-unique",
  "session_id": "session-unique",
  "occurred_at": "2026-12-01T12:00:00+08:00",
  "mode": "practice",
  "question_id": "ORIG-STAT-001",
  "card_id": null,
  "payload": {
    "correct": false,
    "score": 0.5,
    "max_score": 1,
    "topic_id": "conditional-probability",
    "mistake_type": "condition_omitted"
  },
  "schema_version": 1
}
```

使用 `schemas/interactive_event.schema.json` 验证事件。Python 工具位于 `recallforge/interaction/`。工具负责确定性状态传输，不会执行代码题答案，也不宣称实现 FSRS。

## 考试保护

试卷固定题目 ID、分值、来源类别和版本。交卷前只传学习者答案和试卷状态，不返回评分。交卷后再由可信评分上下文返回评分事件。本地演示试卷不包含正确答案密钥。

真实历年题只在学习者明确启动独立模拟考试后使用，题目使用 `PAST-` ID。日常练习使用原创 ID。

## 文本降级

宿主无法传回控件状态时，展示紧凑 JSON 事件区块，并等待学习者将区块粘贴回来。`interaction emit` 和 `interaction reduce` CLI 命令可创建或回放事件记录。

```powershell
recallforge interaction emit AnswerSubmitted --session S1 --mode practice --question ORIG-STAT-001 --payload '{"answer":"..."}'
recallforge interaction reduce events.jsonl --course biostatistics --subject "Biostatistics and Experimental Design"
```

宿主验收必须在真实 AI 产品中进行。使用宿主验收清单检查原生组件是否出现、学习者能否提交答案以及结果是否回到模型。Python 确定性测试只验证协议，不把远程宿主行为当成本地测试结果。
