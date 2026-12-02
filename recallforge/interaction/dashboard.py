"""Honest dashboard values derived only from returned interaction events."""

from __future__ import annotations

from typing import Any

from .state import LearningState


def dashboard_data(state: LearningState) -> dict[str, Any]:
    score = state.score_percent()
    mastery_with_evidence = {}
    for topic_id, values in state.mastery.items():
        item = dict(values)
        evidence_status = item.get("evidence_status")
        if not evidence_status:
            evidence_status = "not_assessed" if item.get("mastery") in (None, "unknown") else "provisional"
        item["evidence_status"] = evidence_status
        mastery_with_evidence[topic_id] = item
    return {
        "course_id": state.course_id or None,
        "subject": state.subject or None,
        "chapter_id": state.chapter_id,
        "module_id": state.module_id,
        "attempted_count": state.attempted_count,
        "correct_count": state.correct_count,
        "accuracy_percent": round(state.correct_count / state.attempted_count * 100, 1) if state.attempted_count else None,
        "score_percent": round(score, 1) if score is not None else None,
        "mastery": mastery_with_evidence,
        "wrongbook_count": len(state.wrongbook_ids),
        "pending_review_count": len(state.pending_reviews),
        "chapter_passed": state.chapter_passed(),
        "next_action": _next_action(state),
    }


def render_dashboard(state: LearningState) -> str:
    data = dashboard_data(state)
    lines = ["RecallForge progress"]
    if data["subject"]:
        lines.append(f"Subject: {data['subject']}")
    if data["chapter_id"]:
        lines.append(f"Chapter: {data['chapter_id']}")
    if data["module_id"]:
        lines.append(f"Module: {data['module_id']}")
    lines.append(f"Answers: {data['attempted_count']} submitted, {data['correct_count']} fully correct")
    lines.append(f"Accuracy: {_display_percent(data['accuracy_percent'])}")
    lines.append(f"Score: {_display_percent(data['score_percent'])}")
    lines.append(f"Wrongbook: {data['wrongbook_count']} · reviews due: {data['pending_review_count']}")
    lines.append(f"Chapter gate: {'passed' if data['chapter_passed'] else 'in progress'}")
    lines.append(f"Next: {data['next_action']}")
    return "\n".join(lines)


def _next_action(state: LearningState) -> str:
    if state.pending_reviews:
        return "review a scheduled card or question"
    if state.wrongbook_ids:
        return "retest a wrongbook item with an original variation"
    if state.chapter_id and not state.chapter_passed():
        return "continue the current module or take the chapter assessment"
    return "choose the next course or learning mode"


def _display_percent(value: float | None) -> str:
    return "not enough submitted answers" if value is None else f"{value:.1f}%"
