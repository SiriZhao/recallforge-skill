# 学习配置

配置使用 JSON，用户可以直接编辑，无需安装额外依赖。协议由 `schemas/profile.schema.json` 和 `recallforge.interaction.profiles` 验证。

| 配置 | 用途 | 主要设置 |
| --- | --- | --- |
| `recallforge-default` | 维护者默认章节复习 | 中文、短讲解、原创日常训练、严格超过 85 分、真题仅用于模拟考试 |
| `recallforge-sprint` | 复习时间较短 | 短提示、每轮 5 题、按考试时间安排复习 |
| `recallforge-deep` | 深入学习 | 详细讲解、每轮 2 题、迁移训练 |

用户覆盖项会与选定配置合并。可调整语言、目标分数、章节门槛与严格程度、每轮题量、教学细节、真题策略、考试反馈时机、UI 偏好、复习策略、跳章设置和学科适配器。

```json
{
  "language": "zh-CN",
  "questions_per_round": 2,
  "chapter_pass_threshold": 90,
  "teaching_detail": "full"
}
```

用户也可以直接用自然语言修改设置。把当前配置记录在状态快照里，避免新会话默默恢复默认值。
