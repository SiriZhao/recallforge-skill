"""Local deterministic quiz, exam, and dashboard state helpers."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Iterable

from ..models import GradingResult, QuizQuestion
from ..tutor.grading import grade_answer
from .events import EventType, InteractionEvent, make_event
from .state import LearningState, apply_event


SUPPORTED_QUESTION_TYPES = {
    "multiple_choice",
    "multi_select",
    "true_false",
    "fill_blank",
    "numeric",
    "calculation",
    "short_answer",
    "derivation",
    "essay",
    "code",
    "sort",
    "match",
    "material_analysis",
    "composite",
    "diagram",
}


@dataclass
class QuizSession:
    session_id: str
    questions: list[QuizQuestion]
    mode: str = "practice"
    answers: dict[str, str] = field(default_factory=dict)
    submitted: set[str] = field(default_factory=set)
    results: dict[str, GradingResult] = field(default_factory=dict)
    exam_submitted: bool = False
    marked_for_review: set[str] = field(default_factory=set)
    exam_version: str = ""
    current_index: int = 0
    submissions: dict[str, tuple[str, list[InteractionEvent]]] = field(default_factory=dict)
    hints_by_question: dict[str, int] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.questions:
            raise ValueError("quiz sessions require at least one question")
        question_ids = [question.question_id for question in self.questions]
        if len(question_ids) != len(set(question_ids)):
            raise ValueError("question ids must be unique within a quiz session")
        if self.mode == "exam" and not self.exam_version:
            frozen = [
                {
                    "question_id": question.question_id,
                    "question_text": question.question_text,
                    "max_score": question.max_score,
                    "source_class": question.source_class,
                }
                for question in self.questions
            ]
            paper = json.dumps(frozen, sort_keys=True, ensure_ascii=False).encode("utf-8")
            self.exam_version = f"EXAM-{hashlib.sha256(paper).hexdigest()[:12]}"

    def question_intent(self, question_id: str) -> dict[str, Any]:
        """Return learner-visible content for a host-owned chat control."""
        question = self._question(question_id)
        return {
            "schema_version": 1,
            "session_id": self.session_id,
            "question_id": question.question_id,
            "mode": self.mode,
            "question_type": question.question_type,
            "prompt": question.question_text,
            "options": list(question.options),
            "max_score": question.max_score,
            "exam_version": self.exam_version or None,
            "feedback_policy": "after_submit" if self.mode == "exam" else "per_answer",
        }

    def submit(self, question_id: str, answer: str, *, submission_id: str | None = None) -> list[InteractionEvent]:
        if self.exam_submitted:
            raise ValueError("exam is already submitted")
        if submission_id and submission_id in self.submissions:
            saved_answer, saved_events = self.submissions[submission_id]
            if saved_answer != answer:
                raise ValueError("a submission id cannot be reused with a different answer")
            return list(saved_events)
        question = self._question(question_id)
        if not answer.strip():
            raise ValueError("answer must not be blank")
        self.answers[question_id] = answer
        self.submitted.add(question_id)
        submitted = make_event(
            EventType.ANSWER_SUBMITTED,
            session_id=self.session_id,
            mode=self.mode,
            question_id=question_id,
            payload={"answer": answer, "submitted": True},
            event_id=_stable_event_id(self.session_id, submission_id, "submitted") if submission_id else None,
        )
        if self.mode == "exam":
            events = [submitted]
            if submission_id:
                self.submissions[submission_id] = (answer, events)
            return events

        result = grade_answer(question, answer)
        self.results[question_id] = result
        graded = make_event(
            EventType.ANSWER_GRADED,
            session_id=self.session_id,
            mode=self.mode,
            question_id=question_id,
            payload={
                "correct": result.correct,
                "score": result.score * question.max_score,
                "max_score": question.max_score,
                "mistake_type": result.mistake_type,
                "topic_id": question.topic_id,
            },
            event_id=_stable_event_id(self.session_id, submission_id, "graded") if submission_id else None,
        )
        events = [submitted, graded]
        if submission_id:
            self.submissions[submission_id] = (answer, events)
        return events

    def submit_batch(self, answers: dict[str, str]) -> list[InteractionEvent]:
        events: list[InteractionEvent] = []
        for question_id, answer in answers.items():
            events.extend(self.submit(question_id, answer))
        return events

    def mark_for_review(self, question_id: str, marked: bool = True) -> None:
        self._question(question_id)
        if self.exam_submitted:
            raise ValueError("exam is already submitted")
        if marked:
            self.marked_for_review.add(question_id)
        else:
            self.marked_for_review.discard(question_id)

    def request_hint(self, question_id: str, level: int = 1) -> InteractionEvent:
        if self.exam_submitted:
            raise ValueError("exam is already submitted")
        self._question(question_id)
        self.hints_by_question[question_id] = self.hints_by_question.get(question_id, 0) + 1
        return make_event(
            EventType.HINT_REQUESTED,
            session_id=self.session_id,
            mode=self.mode,
            question_id=question_id,
            payload={"level": level, "hint_count": self.hints_by_question[question_id]},
        )

    def navigate(self, offset: int = 0, *, question_id: str | None = None) -> InteractionEvent:
        if self.exam_submitted:
            raise ValueError("exam is already submitted")
        if question_id is not None:
            self.current_index = next(
                (index for index, item in enumerate(self.questions) if item.question_id == question_id),
                -1,
            )
            if self.current_index < 0:
                raise KeyError(question_id)
        else:
            self.current_index = min(max(0, self.current_index + offset), len(self.questions) - 1)
        current = self.questions[self.current_index]
        return make_event(
            EventType.QUESTION_PRESENTED,
            session_id=self.session_id,
            mode=self.mode,
            question_id=current.question_id,
            payload={
                "position": self.current_index + 1,
                "question_count": len(self.questions),
                "answered": current.question_id in self.submitted,
                "marked_for_review": current.question_id in self.marked_for_review,
            },
        )

    def submit_exam(self) -> InteractionEvent:
        if self.mode != "exam":
            raise ValueError("only exam sessions can be submitted as an exam")
        if self.exam_submitted:
            raise ValueError("exam is already submitted")
        self.exam_submitted = True
        return make_event(
            EventType.EXAM_SUBMITTED,
            session_id=self.session_id,
            mode=self.mode,
            payload={
                "exam_version": self.exam_version,
                "question_ids": [question.question_id for question in self.questions],
                "answered_count": len(self.submitted),
                "question_count": len(self.questions),
                "marked_for_review": sorted(self.marked_for_review),
                "feedback_policy": "after_submit",
            },
        )

    def assess_chapter(self, score: float, *, threshold: float = 85.0, chapter_id: str = "") -> InteractionEvent:
        if self.mode == "exam" and not self.exam_submitted:
            raise ValueError("submit the exam before chapter assessment")
        return make_event(
            EventType.CHAPTER_ASSESSED,
            session_id=self.session_id,
            mode=self.mode,
            payload={"chapter_id": chapter_id, "score": score, "threshold": threshold, "passed": score > threshold},
        )

    def grade_submitted_exam(self) -> list[InteractionEvent]:
        if self.mode != "exam" or not self.exam_submitted:
            raise ValueError("submit the exam before grading it")
        events = []
        for question_id in sorted(self.submitted):
            question = self._question(question_id)
            result = grade_answer(question, self.answers[question_id])
            self.results[question_id] = result
            events.append(
                make_event(
                    EventType.ANSWER_GRADED,
                    session_id=self.session_id,
                    mode=self.mode,
                    question_id=question_id,
                    payload={
                        "correct": result.correct,
                        "score": result.score * question.max_score,
                        "max_score": question.max_score,
                        "mistake_type": result.mistake_type,
                        "topic_id": question.topic_id,
                        "exam_version": self.exam_version,
                    },
                    event_id=_stable_event_id(
                        self.session_id, f"{self.exam_version}:{question_id}", "exam-graded"
                    ),
                )
            )
        return events

    def _question(self, question_id: str) -> QuizQuestion:
        for question in self.questions:
            if question.question_id == question_id:
                return question
        raise KeyError(question_id)


def _stable_event_id(session_id: str, submission_id: str | None, kind: str) -> str:
    digest = hashlib.sha256(f"{session_id}:{submission_id}:{kind}".encode("utf-8")).hexdigest()[:24]
    return f"evt_{digest}"


def run_events(state: LearningState, events: Iterable[InteractionEvent]) -> LearningState:
    for event in events:
        apply_event(state, event)
    return state
