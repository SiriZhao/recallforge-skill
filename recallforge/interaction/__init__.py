"""Deterministic interaction protocol for host-rendered learning experiences."""

from .events import EventType, InteractionEvent, make_event, validate_event
from .dashboard import dashboard_data, render_dashboard
from .engine import QuizSession, SUPPORTED_QUESTION_TYPES
from .flashcards import Flashcard, due_cards, export_tsv
from .host import CapabilityStatus, HostCapabilities, text_fallback
from .profiles import LearningProfile, load_profile
from .state import LearningState, apply_event, apply_events, compact_snapshot
from .wrongbook import filter_entries, record_retest

__all__ = [
    "CapabilityStatus",
    "EventType",
    "HostCapabilities",
    "InteractionEvent",
    "LearningProfile",
    "LearningState",
    "Flashcard",
    "QuizSession",
    "SUPPORTED_QUESTION_TYPES",
    "text_fallback",
    "apply_event",
    "apply_events",
    "compact_snapshot",
    "dashboard_data",
    "due_cards",
    "export_tsv",
    "filter_entries",
    "make_event",
    "load_profile",
    "record_retest",
    "render_dashboard",
    "validate_event",
]
