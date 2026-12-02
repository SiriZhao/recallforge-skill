"""Versioned learning interaction events.

The model only updates learning state from validated events that carry a
session id and a unique event id. Hosts can render any UI they support and
return the same event envelope through a native callback, structured message,
or text fallback.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping
from uuid import uuid4


class EventType(str, Enum):
    QUESTION_PRESENTED = "QuestionPresented"
    ANSWER_SELECTED = "AnswerSelected"
    ANSWER_SUBMITTED = "AnswerSubmitted"
    ANSWER_GRADED = "AnswerGraded"
    HINT_REQUESTED = "HintRequested"
    CARD_FLIPPED = "CardFlipped"
    CARD_RATED = "CardRated"
    QUIZ_COMPLETED = "QuizCompleted"
    EXAM_SUBMITTED = "ExamSubmitted"
    MISTAKE_RECORDED = "MistakeRecorded"
    REVIEW_SCHEDULED = "ReviewScheduled"
    MASTERY_UPDATED = "MasteryUpdated"
    CHAPTER_PASSED = "ChapterPassed"
    CHAPTER_ASSESSED = "ChapterAssessed"
    SESSION_STARTED = "SessionStarted"
    SESSION_RESUMED = "SessionResumed"


@dataclass(frozen=True)
class InteractionEvent:
    """A serializable, idempotent event returned by a learning host."""

    event_type: str
    session_id: str
    event_id: str = field(default_factory=lambda: f"evt_{uuid4().hex}")
    occurred_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(timespec="seconds")
    )
    mode: str = "practice"
    question_id: str | None = None
    card_id: str | None = None
    payload: dict[str, Any] = field(default_factory=dict)
    schema_version: int = 1

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def make_event(
    event_type: EventType | str,
    *,
    session_id: str,
    mode: str = "practice",
    question_id: str | None = None,
    card_id: str | None = None,
    payload: Mapping[str, Any] | None = None,
    event_id: str | None = None,
    occurred_at: str | None = None,
) -> InteractionEvent:
    """Construct an event without hiding host supplied answer data."""

    return InteractionEvent(
        event_type=event_type.value if isinstance(event_type, EventType) else str(event_type),
        session_id=session_id,
        mode=mode,
        question_id=question_id,
        card_id=card_id,
        payload=dict(payload or {}),
        event_id=event_id or f"evt_{uuid4().hex}",
        occurred_at=occurred_at or datetime.now(timezone.utc).isoformat(timespec="seconds"),
    )


def validate_event(event: InteractionEvent | Mapping[str, Any]) -> InteractionEvent:
    """Validate the transport envelope and return a normalized event."""

    if isinstance(event, Mapping):
        event = InteractionEvent(
            event_type=str(event.get("event_type", "")),
            session_id=str(event.get("session_id", "")),
            event_id=str(event.get("event_id", "")),
            occurred_at=str(event.get("occurred_at", "")),
            mode=str(event.get("mode", "practice")),
            question_id=event.get("question_id"),
            card_id=event.get("card_id"),
            payload=dict(event.get("payload") or {}),
            schema_version=int(event.get("schema_version", 1)),
        )
    if not event.event_type or not event.session_id or not event.event_id:
        raise ValueError("interaction events require event_type, session_id, and event_id")
    if event.schema_version != 1:
        raise ValueError(f"unsupported interaction schema version: {event.schema_version}")
    if event.event_type not in {item.value for item in EventType}:
        raise ValueError(f"unsupported interaction event type: {event.event_type}")
    if not isinstance(event.payload, dict):
        raise ValueError("interaction event payload must be an object")
    return event
