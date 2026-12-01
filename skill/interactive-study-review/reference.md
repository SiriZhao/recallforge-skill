# Interactive Study & Review 参考协议

## 1. 状态字段

状态快照推荐使用 JSON 结构，便于复制、比较和人工修订。字段可以省略，但不能把未知值伪装成 0、已完成或已掌握。

```json
{
  "state_version": 1,
  "session_id": "ISR-2026-12-01-001",
  "subject": "",
  "language": "zh-CN",
  "mode": "practice",
  "goal": "",
  "sources": [
    {
      "source_id": "SRC-01",
      "source_class": "textbook",
      "title": "",
      "version_or_date": "",
      "readable": "unknown",
      "allowed_use": ["framework", "explanation"]
    }
  ],
  "chapters": [
    {
      "chapter_id": "C01",
      "title": "",
      "status": "not_started",
      "mastery": "unknown",
      "modules": [],
      "last_reviewed": null,
      "next_review": null,
      "blocker": null
    }
  ],
  "question_bank": {
    "practice_ids": [],
    "exam_ids": [],
    "exam_versions": []
  },
  "error_pool": [],
  "reviews": [],
  "pending_action": "",
  "uncertainties": [],
  "last_updated": ""
}
```

## 2. 掌握度

建议使用离散标签而不是虚构的精确概率：

`unknown` → `introduced` → `developing` → `ready` → `stable`。

标签变化必须有证据。一次正确选择不能直接变成 `stable`。章节综合卷的分数只决定是否过关，不替代模块级证据。

## 3. 错因分类

使用一到两个主标签：

- `recall`：定义、事实或公式想不起来。
- `discrimination`：相邻概念、题型或条件混淆。
- `method`：方法选择、算法或证明路径错误。
- `execution`：代入、计算、代码、单位或格式错误。
- `interpretation`：结果解释或证据边界错误。
- `communication`：步骤缺失、表达不完整或没有回答题干。
- `attention`：审题、漏项或时间分配问题。
- `unknown`：信息不足，等待学习者补充过程。

## 4. 复测安排

默认按难度和错因安排间隔：

| 结果 | 下一次安排 |
| --- | --- |
| 未作答或完全错误 | 同轮讲解后给一题同构题，随后在下一次会话回归 |
| 部分正确 | 先做最小变式，再在 1–3 个学习单元后复测 |
| 正确但使用提示 | 在 2–4 个学习单元后无提示复测 |
| 无提示正确 | 在跨章累积或期末模拟中回归 |

这里的“学习单元”是对话中实际完成的一段学习活动，不代表后台定时器或自动提醒。

## 5. 模拟卷版本

模拟卷使用不可变的 `exam_version`，例如 `EXAM-C02-V01`。版本记录题号、分值、来源类别、出题日期和评分规则哈希或简短版本说明。交卷后不能悄悄替换题目或分值。真题卷和原创卷使用不同版本前缀。

## 6. 评分记录

每道题的反馈至少包含：

```text
题目ID：
提交方式：native_control | text | code | formula | upload | unknown
得分：/满分
知识点：
评分依据：
保留的步骤或证据：
失分点：
错因：
提示级别：0 | 1 | 2 | 3
掌握度变化：
变式题ID：
下次复测：
```

## 7. 真题安全边界

真题可以用于：考试风格摘要、章节覆盖统计、题型与分值分析、独立模拟考试。

真题不能直接用于：日常诊断题、专项题、错题改写题、章节综合原创题和示范答案。若用户要求复述真题，先确认当前模式为 `exam`，并保持 `PAST-` ID 与原评分细则。
