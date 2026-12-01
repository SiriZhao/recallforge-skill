# 模拟卷蓝图

每个版本固定题号、分值和来源类别。交卷后再批改。

```text
exam_version：EXAM-ORIG-C01-V01
exam_kind：original | past_exam
subject：
scope：
created_at：
feedback_policy：hidden_until_submit
grading_policy：

题号 | 题目ID | 类型 | 知识点 | 分值 | 来源类别 | rubric_id
1 | ORIG-C01-001 | 计算 |  |  | original | R-01
2 | ORIG-C01-002 | 简答 |  |  | original | R-02
3 | ORIG-C01-003 | 选择 |  |  | original | R-03

total_score：100
pass_rule：score > 85
submitted：no
graded：no
```

`past_exam` 版本只能使用 `PAST-` 题目 ID，并保留原题、原答案和原评分细则。不要把该版本中的题复制到原创版本。
