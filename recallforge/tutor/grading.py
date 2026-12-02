from __future__ import annotations

import json
import re

from ..i18n import t
from ..models import GradingResult, QuizQuestion, StudentModel
from ..student.mastery import compute_mastery

# Bilingual keyword aliases so a Chinese answer to an English reference (or vice
# versa) is graded by meaning, not just token identity.
BILINGUAL_ALIASES = {
    "standardize": "标准化",
    "standard": "标准",
    "normal": "正态",
    "table": "表",
    "use": "用",
    "calculate": "计算",
    "formula": "公式",
    "condition": "条件",
    "unit": "单位",
    "significant": "有效数字",
    "substitute": "代入",
    "solve": "求解",
    "definition": "定义",
    "mean": "均值",
    "variance": "方差",
    "probability": "概率",
    "random": "随机",
    "derivative": "导数",
    "integral": "积分",
    "limit": "极限",
    "matrix": "矩阵",
    "eigenvalue": "特征值",
    "titration": "滴定",
    "photosynthesis": "光合作用",
}


def grade_answer(
    question: QuizQuestion,
    user_answer: str,
    *,
    student: StudentModel | None = None,
    locale: str = "zh-CN",
) -> GradingResult:
    """Grade one answer with process analysis, not just correct/wrong.

    Supports: multiple choice (exact option), fill-blank (normalized match),
    short answer / calculation / derivation / essay / diagram (keyword + length
    heuristics), bilingual (zh/en answers both accepted).
    """
    zh = locale.startswith("zh")
    correct, score, process = _grade(question, user_answer, zh)
    mistake_type = _classify_mistake(question, user_answer, correct)
    feedback = _feedback(question, correct, mistake_type, zh)
    return GradingResult(
        question_id=question.question_id,
        correct=correct,
        score=score,
        feedback=feedback,
        process_analysis=process,
        mistake_type=mistake_type,
        concept_gap_topic=question.topic_id,
        evidence_refs=list(question.evidence_refs),
    )


def _grade(question: QuizQuestion, user_answer: str, zh: bool) -> tuple[bool, float, str]:
    user = (user_answer or "").strip()
    correct = (question.correct_answer or "").strip()
    if not user:
        return False, 0.0, "未作答" if zh else "no answer"

    accepted = [correct, *question.accepted_answers]

    if question.question_type in ("multiple_choice", "true_false"):
        ok = user.lower() == correct.lower()
        return ok, 1.0 if ok else 0.0, "选项匹配" if zh else "option match"

    if question.question_type == "multi_select":
        expected = _answer_set(accepted)
        selected = _answer_set([user])
        if not expected:
            return False, 0.0, "缺少有效标准答案" if zh else "no valid answer key"
        hits = len(expected & selected)
        extras = len(selected - expected)
        score = max(0.0, (hits - extras) / len(expected))
        return score == 1.0, score, "多选按命中项和错选项计分" if zh else "multi-select scored by hits and incorrect selections"

    if question.question_type == "fill_blank":
        accepted_values = [_normalize(value) for value in accepted if value]
        ok = _normalize(user) in accepted_values
        return ok, 1.0 if ok else 0.0, "填空匹配" if zh else "fill-blank match"

    if question.question_type == "numeric":
        user_number = _first_number(user)
        answer_numbers = [_first_number(value) for value in accepted if value]
        expected_number = next((value for value in answer_numbers if value is not None), None)
        if user_number is None or expected_number is None:
            return False, 0.0, "数值格式无效" if zh else "invalid numeric answer"
        ok = abs(user_number - expected_number) <= question.numeric_tolerance
        return ok, 1.0 if ok else 0.0, "数值容差匹配" if zh else "numeric tolerance match"

    if question.question_type in ("sort", "match"):
        expected_value = _structured_answer(correct)
        user_value = _structured_answer(user)
        accepted_values = [_structured_answer(value) for value in question.accepted_answers]
        ok = user_value == expected_value or user_value in accepted_values
        return ok, 1.0 if ok else 0.0, "结构化答案匹配" if zh else "structured answer match"

    if question.rubric:
        score, process = _rubric_score(question.rubric, user, zh)
        return score >= 1.0, score, process

    # free-text: keyword + coverage heuristic, with process analysis
    keywords = _extract_keywords(correct)
    hits = [k for k in keywords if _keyword_in_answer(k, _normalize(user))]
    coverage = len(hits) / max(1, len(keywords))
    length_ok = len(user) >= max(20, len(correct) * 0.4)
    process = _process_analysis(question, user, hits, zh)
    if coverage >= 0.7 and length_ok:
        return True, 0.9, process
    if coverage >= 0.5:
        return False, 0.6, process
    return False, 0.3, process


def _answer_set(values: list[str]) -> set[str]:
    result: set[str] = set()
    for value in values:
        if not value:
            continue
        try:
            parsed = json.loads(value)
        except (json.JSONDecodeError, TypeError):
            parsed = re.split(r"[,，;；\s]+", value.strip())
        if isinstance(parsed, (list, tuple, set)):
            result.update(_normalize(str(item)) for item in parsed if str(item).strip())
        else:
            result.add(_normalize(str(parsed)))
    return result


def _first_number(value: str) -> float | None:
    match = re.search(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?", value.replace(",", ""))
    if not match:
        return None
    try:
        return float(match.group(0))
    except ValueError:
        return None


def _structured_answer(value: str):
    try:
        parsed = json.loads(value)
    except (json.JSONDecodeError, TypeError):
        return [_normalize(part) for part in re.split(r"[,，;；\n]+", value) if part.strip()]
    if isinstance(parsed, dict):
        return {str(key): _structured_answer(json.dumps(item, ensure_ascii=False)) if isinstance(item, (dict, list)) else _normalize(str(item)) for key, item in parsed.items()}
    if isinstance(parsed, list):
        return [_structured_answer(json.dumps(item, ensure_ascii=False)) if isinstance(item, (dict, list)) else _normalize(str(item)) for item in parsed]
    return _normalize(str(parsed))


def _rubric_score(rubric: list[dict], answer: str, zh: bool) -> tuple[float, str]:
    normalized = _normalize(answer)
    total = sum(float(item.get("points", 1.0)) for item in rubric)
    if total <= 0:
        return 0.0, "评分细则没有有效分值" if zh else "rubric has no positive points"
    earned = 0.0
    matched = []
    for item in rubric:
        keys = item.get("accepted_answers", item.get("keywords", []))
        if isinstance(keys, str):
            keys = [keys]
        if keys and any(_normalize(str(key)) in normalized for key in keys):
            points = float(item.get("points", 1.0))
            earned += points
            matched.append(str(item.get("label", item.get("id", keys[0]))))
    score = min(1.0, earned / total)
    if zh:
        return score, f"评分细则命中 {earned:g}/{total:g} 分：{'、'.join(matched) or '无'}"
    return score, f"Rubric matched {earned:g}/{total:g} points: {', '.join(matched) or 'none'}"


def _normalize(text: str) -> str:
    return re.sub(r"\s+", "", (text or "").lower())



def _keyword_in_answer(keyword: str, user_normalized: str) -> bool:
    """A reference keyword matches if the token OR its bilingual alias appears."""
    if keyword and _normalize(keyword) in user_normalized:
        return True
    alias = BILINGUAL_ALIASES.get(keyword.lower())
    return bool(alias and _normalize(alias) in user_normalized)

def _extract_keywords(text: str) -> list[str]:
    """Extract meaningful keywords from the reference answer (zh/en)."""
    tokens = re.findall(r"[\u4e00-\u9fff]{2,6}|[A-Za-z][A-Za-z0-9_]{2,}", text or "")
    stop = {"the", "and", "for", "with", "that", "this", "from", "write", "state", "使用", "写出", "注意"}
    return [token for token in tokens if token.lower() not in stop][:8]


def _process_analysis(question: QuizQuestion, user: str, hits: list[str], zh: bool) -> str:
    if zh:
        if hits:
            return f"命中了 {len(hits)} 个关键点：{'、'.join(hits[:4])}；步骤基本完整。"
        return "未命中参考答案的关键点；请检查公式/定义是否用对。"
    if hits:
        return f"Matched {len(hits)} key points: {', '.join(hits[:4])}; steps look complete."
    return "No key points from the reference matched; check formula/definition."


def _classify_mistake(question: QuizQuestion, user_answer: str, correct: bool) -> str:
    if correct:
        return "none"
    user = _normalize(user_answer)
    if question.question_type == "calculation":
        return "calculation_error"
    if question.question_type == "multiple_choice":
        return "concept_gap"
    if not user:
        return "question_misread"
    return "method_selection"


def _feedback(question: QuizQuestion, correct: bool, mistake_type: str, zh: bool) -> str:
    if correct:
        return "回答正确。请对照标准步骤检查是否遗漏条件。" if zh else "Correct. Re-check you did not omit conditions."
    hint = {
        "concept_gap": "概念有缺口，先复习定义。",
        "calculation_error": "计算错误，请重算并核对单位/有效数字。",
        "question_misread": "审题不清，先圈出关键词。",
        "method_selection": "方法选择有误，回顾该方法的使用条件。",
    }
    if zh:
        return "回答不正确。" + hint.get(mistake_type, "请对照讲解复习。")
    en_hint = {
        "concept_gap": "Concept gap; review the definition first.",
        "calculation_error": "Calculation error; redo and check units/sig figs.",
        "question_misread": "Question misread; circle the keywords first.",
        "method_selection": "Wrong method; review the conditions for this method.",
    }
    return "Incorrect. " + en_hint.get(mistake_type, "Review the explanation.")


def record_grading_to_student(
    student: StudentModel,
    question: QuizQuestion,
    result: GradingResult,
    *,
    today: str | None = None,
) -> StudentModel:
    """Feed a graded answer into the student model (mastery update)."""
    from ..student.sessions import AnswerResult, record_answer

    mistake = None if result.correct else result.mistake_type
    if mistake == "none":
        mistake = None
    answer = AnswerResult(
        topic_id=question.topic_id,
        correct=result.correct,
        difficulty=question.level,
        used_hint=False,
        mistake_type=mistake,
        question_type=question.question_type,
        is_new_form=question.level >= 3,
        score=result.score,
    )
    record_answer(student, answer, today=today)
    return student
