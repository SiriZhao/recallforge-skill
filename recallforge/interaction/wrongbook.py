"""Small helpers for filtering and recording real wrongbook retests."""

from __future__ import annotations

from datetime import date
from typing import Any, Iterable


def filter_entries(
    entries: Iterable[dict[str, Any]],
    *,
    chapter_id: str | None = None,
    topic_id: str | None = None,
    mistake_type: str | None = None,
    include_resolved: bool = False,
) -> list[dict[str, Any]]:
    selected = []
    for entry in entries:
        if not include_resolved and entry.get("resolved"):
            continue
        if chapter_id and entry.get("chapter_id") != chapter_id:
            continue
        if topic_id and entry.get("topic_id") != topic_id:
            continue
        diagnosis = entry.get("diagnosis") or entry.get("wrong_reason")
        if mistake_type and diagnosis != mistake_type:
            continue
        selected.append(entry)
    return selected


def record_retest(entry: dict[str, Any], *, correct: bool, question_id: str, score: float | None = None, today: date | None = None) -> dict[str, Any]:
    today = today or date.today()
    history = list(entry.get("retest_history") or [])
    history.append({"date": today.isoformat(), "question_id": question_id, "correct": correct, "score": score})
    updated = {**entry, "retest_history": history, "last_retested": today.isoformat(), "resolved": correct}
    if correct:
        updated["resolved_date"] = today.isoformat()
    else:
        updated.pop("resolved_date", None)
        updated["next_review_date"] = today.isoformat()
    return updated
