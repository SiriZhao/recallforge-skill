"""Small event reducer for resumable learning sessions."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Iterable, Mapping

from .events import EventType, InteractionEvent, validate_event


@dataclass
class LearningState:
    """Canonical state that can be serialized into a compact chat snapshot."""

    state_version: int = 1
    session_id: str = ""
    course_id: str = ""
    subject: str = ""
    language: str = "zh-CN"
    mode: str = "chapter_review"
    profile_id: str | None = None
    profile_overrides: dict[str, Any] = field(default_factory=dict)
    source_refs: list[dict[str, Any]] = field(default_factory=list)
    chapter_id: str | None = None
    module_id: str | None = None
    current_question_id: str | None = None
    current_card_id: str | None = None
    pending_answers: dict[str, str] = field(default_factory=dict)
    hints_by_question: dict[str, int] = field(default_factory=dict)
    answered_question_ids: list[str] = field(default_factory=list)
    correct_count: int = 0
    attempted_count: int = 0
    score_points: float = 0.0
    score_total: float = 0.0
    wrongbook_ids: list[str] = field(default_factory=list)
    wrongbook: list[dict[str, Any]] = field(default_factory=list)
    pending_reviews: list[dict[str, Any]] = field(default_factory=list)
    cards: dict[str, dict[str, Any]] = field(default_factory=dict)
    mastery: dict[str, dict[str, Any]] = field(default_factory=dict)
    chapters: dict[str, dict[str, Any]] = field(default_factory=dict)
    exam: dict[str, Any] = field(default_factory=dict)
    quiz: dict[str, Any] = field(default_factory=dict)
    processed_event_ids: list[str] = field(default_factory=list)
    last_event_id: str | None = None

    def score_percent(self) -> float | None:
        if not self.score_total:
            return None
        return self.score_points / self.score_total * 100

    def chapter_passed(self, chapter_id: str | None = None) -> bool:
        chapter = self.chapters.get(chapter_id or self.chapter_id or "", {})
        return bool(chapter.get("passed", False))

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def apply_event(state: LearningState, raw_event: InteractionEvent | Mapping[str, Any]) -> LearningState:
    event = validate_event(raw_event)
    if event.event_id == state.last_event_id or event.event_id in state.processed_event_ids:
        return state
    if not state.session_id:
        state.session_id = event.session_id
    elif state.session_id != event.session_id:
        raise ValueError("event session_id does not match learning state")

    payload = event.payload
    if event.event_type == EventType.QUESTION_PRESENTED:
        state.current_question_id = event.question_id
    elif event.event_type == EventType.ANSWER_SELECTED:
        state.current_question_id = event.question_id or state.current_question_id
    elif event.event_type == EventType.ANSWER_SUBMITTED:
        state.current_question_id = event.question_id or state.current_question_id
        if event.question_id and "answer" in payload:
            state.pending_answers[event.question_id] = str(payload["answer"])
    elif event.event_type == EventType.ANSWER_GRADED:
        if event.mode == "exam" and not state.exam.get("submitted"):
            raise ValueError("exam answers cannot be graded before submission")
        question_id = event.question_id or payload.get("question_id")
        if question_id and question_id not in state.answered_question_ids:
            state.answered_question_ids.append(question_id)
        if question_id:
            state.pending_answers.pop(str(question_id), None)
        state.attempted_count += 1
        if payload.get("correct") is True:
            state.correct_count += 1
        state.score_points += float(payload.get("score", 0.0) or 0.0)
        state.score_total += float(payload.get("max_score", 1.0) or 1.0)
        if payload.get("topic_id"):
            state.mastery.setdefault(str(payload["topic_id"]), {}).update(
                {key: payload[key] for key in ("mastery", "mastery_score", "confidence") if key in payload}
            )
    elif event.event_type == EventType.CARD_FLIPPED:
        state.current_card_id = event.card_id or state.current_card_id
    elif event.event_type == EventType.CARD_RATED:
        card_id = event.card_id or payload.get("card_id")
        if card_id:
            state.cards[str(card_id)] = {**state.cards.get(str(card_id), {}), **payload}
            state.pending_reviews = [item for item in state.pending_reviews if item.get("card_id") != card_id]
            if payload.get("next_review_date"):
                state.pending_reviews.append(
                    {"card_id": card_id, "next_review_date": payload["next_review_date"]}
                )
    elif event.event_type == EventType.MISTAKE_RECORDED:
        mistake_id = str(payload.get("mistake_id") or event.question_id or "")
        if mistake_id and mistake_id not in state.wrongbook_ids:
            state.wrongbook_ids.append(mistake_id)
        if mistake_id:
            existing = next((item for item in state.wrongbook if item.get("mistake_id") == mistake_id), None)
            entry = {"mistake_id": mistake_id, "question_id": event.question_id, **payload}
            if existing:
                state.wrongbook[state.wrongbook.index(existing)] = {**existing, **entry}
            else:
                state.wrongbook.append(entry)
            if payload.get("resolved") is True:
                state.pending_reviews = [item for item in state.pending_reviews if item.get("mistake_id") != mistake_id]
    elif event.event_type == EventType.REVIEW_SCHEDULED:
        item = dict(payload)
        key = "card_id" if item.get("card_id") else "mistake_id" if item.get("mistake_id") else "question_id"
        identifier = item.get(key)
        if identifier:
            existing = next((value for value in state.pending_reviews if value.get(key) == identifier), None)
            if existing:
                state.pending_reviews[state.pending_reviews.index(existing)] = {**existing, **item}
            else:
                state.pending_reviews.append(item)
    elif event.event_type == EventType.CHAPTER_ASSESSED:
        chapter_id = str(payload.get("chapter_id") or state.chapter_id or "")
        score = payload.get("score")
        threshold = float(payload.get("threshold", 85))
        if chapter_id and score is not None:
            state.chapters.setdefault(chapter_id, {}).update(
                {"passed": float(score) > threshold, "score": float(score), "threshold": threshold, "assessed_at": payload.get("assessed_at")}
            )
    elif event.event_type == EventType.CHAPTER_PASSED:
        chapter_id = str(payload.get("chapter_id") or state.chapter_id or "")
        score = payload.get("score")
        threshold = float(payload.get("threshold", 85))
        if chapter_id and score is not None and float(score) > threshold:
            state.chapters.setdefault(chapter_id, {}).update(
                {"passed": True, "score": float(score), "threshold": threshold, "passed_at": payload.get("passed_at")}
            )
    elif event.event_type == EventType.HINT_REQUESTED:
        question_id = event.question_id or str(payload.get("question_id") or "")
        if question_id:
            state.hints_by_question[question_id] = state.hints_by_question.get(question_id, 0) + 1
    elif event.event_type == EventType.MASTERY_UPDATED:
        topic_id = str(payload.get("topic_id") or "")
        if topic_id:
            state.mastery.setdefault(topic_id, {}).update(
                {key: payload[key] for key in ("mastery", "evidence_status", "mastery_score", "confidence", "last_reviewed") if key in payload}
            )
    elif event.event_type == EventType.QUIZ_COMPLETED:
        state.quiz.update(payload)
    elif event.event_type == EventType.EXAM_SUBMITTED:
        if state.exam.get("submitted"):
            raise ValueError("exam has already been submitted")
        state.exam.update({"submitted": True, **payload})
    elif event.event_type in {EventType.SESSION_STARTED, EventType.SESSION_RESUMED}:
        state.mode = str(payload.get("mode") or state.mode)

    state.last_event_id = event.event_id
    state.processed_event_ids.append(event.event_id)
    return state


def apply_events(state: LearningState, events: Iterable[InteractionEvent | Mapping[str, Any]]) -> LearningState:
    for event in events:
        apply_event(state, event)
    return state


def compact_snapshot(state: LearningState, *, include_event_ids: bool = True) -> dict[str, Any]:
    """Return a small resume payload without duplicating question text or sources."""

    snapshot = {
        "state_version": state.state_version,
        "session_id": state.session_id,
        "course_id": state.course_id,
        "subject": state.subject,
        "language": state.language,
        "mode": state.mode,
        "profile_id": state.profile_id,
        "profile_overrides": state.profile_overrides,
        "source_refs": state.source_refs[-50:],
        "chapter_id": state.chapter_id,
        "module_id": state.module_id,
        "current_question_id": state.current_question_id,
        "current_card_id": state.current_card_id,
        "pending_answers": state.pending_answers,
        "hints_by_question": state.hints_by_question,
        "attempted_count": state.attempted_count,
        "correct_count": state.correct_count,
        "score_percent": state.score_percent(),
        "score_points": state.score_points,
        "score_total": state.score_total,
        "answered_question_ids": state.answered_question_ids,
        "wrongbook_ids": state.wrongbook_ids[-30:],
        "wrongbook": state.wrongbook[-30:],
        "pending_reviews": state.pending_reviews[-30:],
        "cards": dict(list(state.cards.items())[-50:]),
        "mastery": state.mastery,
        "chapters": state.chapters,
        "exam": state.exam,
        "quiz": state.quiz,
        "last_event_id": state.last_event_id,
    }
    if include_event_ids:
        snapshot["processed_event_ids"] = state.processed_event_ids[-100:]
    return snapshot


def state_from_snapshot(snapshot: Mapping[str, Any]) -> LearningState:
    allowed = {field.name for field in LearningState.__dataclass_fields__.values()}
    values = {key: value for key, value in snapshot.items() if key in allowed}
    values.pop("score_percent", None)
    return LearningState(**values)
