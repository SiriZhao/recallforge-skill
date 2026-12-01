# 可复制学习状态快照

复制下面代码块到下一次对话。把未知项保留为 `unknown`，不要用猜测填充。

```json
{
  "state_version": 1,
  "session_id": "ISR-YYYY-MM-DD-001",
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
      "modules": [
        {
          "module_id": "C01-M01",
          "title": "",
          "status": "not_started",
          "mastery": "unknown",
          "last_reviewed": null,
          "next_review": null,
          "blocker": null
        }
      ],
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
  "error_pool": [
    {
      "question_id": "",
      "knowledge_points": [],
      "error_type": "unknown",
      "score": null,
      "max_score": null,
      "hint_level": null,
      "variant_ids": [],
      "last_retested": null,
      "next_review": null,
      "status": "open"
    }
  ],
  "reviews": [],
  "pending_action": "",
  "uncertainties": [],
  "last_updated": ""
}
```

## 快照增量

如果完整快照太长，可以只复制以下增量，并保留对应的 `session_id` 和 `last_updated`：

```text
session_id：
本轮完成：
新增题目 ID：
得分与评分依据：
错因与掌握度变化：
错题池变化：
下一次复测：
待办：
未决问题：
```
