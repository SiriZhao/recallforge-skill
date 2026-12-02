from __future__ import annotations

from datetime import date
from pathlib import Path

from ..models import StudentModel, TopicMastery, _now_iso
from ..state.isolation import StateContaminationError, find_mock_markers
from .mastery import compute_mastery


MISTAKE_TYPES = {
    "concept_confusion": "mistake.concept_confusion",
    "formula_error": "mistake.formula_error",
    "condition_omitted": "mistake.condition_omitted",
    "unit_error": "mistake.unit_error",
    "misread": "mistake.misread",
    "step_omission": "mistake.step_omission",
    "calculation_error": "mistake.calculation_error",
    "recall_weakness": "mistake.recall_weakness",
    "transfer_failure": "mistake.transfer_failure",
}


def localize_mistake_type(mistake_type: str, locale: str = "zh-CN") -> str:
    """Localize a mistake type key for display (e.g. wrongbook reason)."""
    from ..i18n import t
    return t(locale, MISTAKE_TYPES.get(mistake_type or "", "mistake.unknown"))


class AnswerResult:
    """One graded answer outcome (real data, never fabricated)."""

    def __init__(
        self,
        *,
        topic_id: str,
        correct: bool,
        difficulty: int = 2,
        used_hint: bool = False,
        mistake_type: str | None = None,
        question_type: str = "short_answer",
        is_new_form: bool = False,
        score: float | None = None,
    ):
        self.topic_id = topic_id
        self.correct = correct
        self.difficulty = difficulty
        self.used_hint = used_hint
        self.mistake_type = mistake_type
        self.question_type = question_type
        self.is_new_form = is_new_form
        self.score = float(correct) if score is None else float(score)


def _get_or_create(model: StudentModel, topic_id: str) -> TopicMastery:
    if topic_id not in model.topics:
        model.topics[topic_id] = TopicMastery(topic_id=topic_id)
    return model.topics[topic_id]


def record_answer(model: StudentModel, answer: AnswerResult, *, today: str | None = None) -> StudentModel:
    """Record one real answer into the student model. This is the ONLY path that
    mutates mastery. Rejects fabricated/mock answers."""
    if not answer.topic_id:
        raise ValueError("answer requires a topic_id")
    # real-only: refuse to persist mock/synthetic answers into real state
    if answer.correct not in (True, False):
        raise StateContaminationError("answer.correct must be a real boolean")
    if not 0.0 <= answer.score <= 1.0:
        raise ValueError("answer.score must be between 0 and 1")
    today = today or date.today().isoformat()

    topic = _get_or_create(model, answer.topic_id)
    if topic.points_available <= 0 and topic.questions_attempted > 0:
        legacy_accuracy = topic.accuracy
        if legacy_accuracy is None:
            legacy_accuracy = max(0, topic.questions_attempted - topic.wrong_count) / topic.questions_attempted
        topic.points_available = float(topic.questions_attempted)
        topic.points_earned = float(legacy_accuracy) * topic.points_available
    topic.questions_attempted += 1
    topic.points_earned += answer.score
    topic.points_available += 1.0
    topic.score_mean = topic.points_earned / topic.points_available
    if answer.correct:
        topic.consecutive_correct += 1
        if answer.is_new_form:
            topic.successful_variations_since_error += 1
    else:
        topic.consecutive_correct = 0
        topic.successful_variations_since_error = 0
    if answer.correct:
        topic.wrong_count += 0  # unchanged
    else:
        topic.wrong_count += 1
        if answer.mistake_type:
            topic.mistake_types.append(answer.mistake_type)

    # difficulty coverage
    key = str(answer.difficulty)
    topic.difficulty_coverage[key] = topic.difficulty_coverage.get(key, 0) + 1
    # question type coverage
    topic.question_type_coverage[answer.question_type] = (
        topic.question_type_coverage.get(answer.question_type, 0) + 1
    )
    # transfer performance
    if answer.is_new_form:
        topic.transfer_performance["new_form"] = topic.transfer_performance.get("new_form", 0) + 1
        if answer.correct:
            topic.transfer_performance["new_form_correct"] = (
                topic.transfer_performance.get("new_form_correct", 0) + 1
            )
    else:
        topic.transfer_performance["same_form"] = topic.transfer_performance.get("same_form", 0) + 1

    # recompute accuracy (correct / attempted)
    correct_count = topic.questions_attempted - topic.wrong_count
    topic.accuracy = correct_count / topic.questions_attempted

    # hint dependency: fraction of correct answers that used a hint
    hints_used = topic.difficulty_coverage.get("hints", 0)
    if answer.used_hint and answer.correct:
        hints_used += 1
    topic.difficulty_coverage["hints"] = hints_used
    correct_with_hints = hints_used
    total_correct = max(1, correct_count)
    topic.hint_dependency = min(1.0, correct_with_hints / total_correct)

    if not answer.correct:
        topic.evidence_status = "weak"
    elif (
        topic.consecutive_correct >= 3
        and topic.successful_variations_since_error >= 2
        and topic.score_mean >= 0.85
        and topic.hint_dependency <= 0.25
    ):
        topic.evidence_status = "stable"
    elif answer.is_new_form and topic.wrong_count > 0:
        topic.evidence_status = "retested"
    else:
        topic.evidence_status = "provisional"

    topic.last_reviewed = today
    topic.updated_at = _now_iso()
    compute_mastery(topic)
    model.review_history.append(
        {
            "date": today,
            "topic_id": answer.topic_id,
            "correct": answer.correct,
            "score": answer.score,
            "difficulty": answer.difficulty,
            "used_hint": answer.used_hint,
            "question_type": answer.question_type,
            "is_new_form": answer.is_new_form,
        }
    )
    model.last_updated = today
    return model


def record_wrongbook_entry(model: StudentModel, answer: AnswerResult, *, question_text: str, correct_answer: str, user_answer: str) -> dict:
    """Record a wrong answer into the wrongbook (only real wrong answers)."""
    if answer.correct:
        raise ValueError("wrongbook entries require an incorrect answer")
    if find_mock_markers({"user_answer": user_answer, "question_text": question_text}):
        raise StateContaminationError("refusing to record fabricated wrongbook content")
    return {
        "question_text": question_text,
        "user_answer": user_answer,
        "correct_answer": correct_answer,
        "topic_id": answer.topic_id,
        "wrong_reason": localize_mistake_type(answer.mistake_type or "", "zh-CN"),
        "trap_type": answer.mistake_type or "unknown",
        "date": date.today().isoformat(),
    }
