"""Host capability declarations and honest fallback decisions."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class CapabilityStatus(str, Enum):
    CONFIRMED = "confirmed"
    AVAILABLE_LOCALLY = "available_locally"
    NOT_VERIFIED = "not_verified"
    UNSUPPORTED = "unsupported"
    REQUIRES_AUTHORIZATION = "requires_authorization"


CAPABILITY_NAMES = (
    "native_quiz_ui",
    "native_chat_components",
    "form_input",
    "state_callback",
    "conversation_message_submission",
    "file_access",
    "multimodal_vision",
    "code_execution",
    "persistent_storage",
    "skill_discovery",
    "plugin_installation",
    "document_generation",
    "math_rendering",
    "chart_rendering",
)


@dataclass
class HostCapabilities:
    """A host-specific capability report.

    Every field is explicit so a text-only host cannot accidentally inherit a
    claim made for a richer host.
    """

    host: str
    host_version: str | None = None
    capabilities: dict[str, str] = field(default_factory=dict)
    notes: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        for name in CAPABILITY_NAMES:
            self.capabilities.setdefault(name, CapabilityStatus.NOT_VERIFIED.value)

    def status(self, name: str) -> CapabilityStatus:
        if name not in CAPABILITY_NAMES:
            raise KeyError(name)
        return CapabilityStatus(self.capabilities[name])

    def supports(self, name: str) -> bool:
        return self.status(name) in {
            CapabilityStatus.CONFIRMED,
            CapabilityStatus.AVAILABLE_LOCALLY,
        }

    def render_strategy(self) -> str:
        has_native_control = any(
            self.status(name) == CapabilityStatus.CONFIRMED
            for name in ("native_quiz_ui", "native_chat_components", "form_input")
        )
        has_result_path = any(
            self.status(name) == CapabilityStatus.CONFIRMED
            for name in ("state_callback", "conversation_message_submission")
        )
        if has_native_control and has_result_path:
            return "interactive"
        return "structured_text"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def text_fallback(event: InteractionEventLike) -> str:
    """Create a copyable structured result when callbacks are unavailable."""

    payload = event.payload
    lines = [
        f"RecallForge event: {event.event_type}",
        f"session_id: {event.session_id}",
        f"event_id: {event.event_id}",
    ]
    if event.question_id:
        lines.append(f"question_id: {event.question_id}")
    if event.card_id:
        lines.append(f"card_id: {event.card_id}")
    for key in sorted(payload):
        lines.append(f"{key}: {payload[key]}")
    return "\n".join(lines)


class InteractionEventLike:
    event_type: str
    session_id: str
    event_id: str
    question_id: str | None
    card_id: str | None
    payload: dict[str, Any]
