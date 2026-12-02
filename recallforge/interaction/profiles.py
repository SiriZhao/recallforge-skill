"""Load and merge JSON learning profiles without adding a YAML dependency."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping


REQUIRED_KEYS = {
    "profile_id",
    "name",
    "chapter_pass_threshold",
    "strict_chapter_gate",
    "past_exam_policy",
    "ui_preference",
}


@dataclass(frozen=True)
class LearningProfile:
    values: dict[str, Any]

    @property
    def profile_id(self) -> str:
        return str(self.values["profile_id"])

    @property
    def chapter_pass_threshold(self) -> float:
        return float(self.values["chapter_pass_threshold"])

    def chapter_passes(self, score: float) -> bool:
        return score > self.chapter_pass_threshold if self.values.get("strict_chapter_gate", True) else score >= self.chapter_pass_threshold

    def merged(self, overrides: Mapping[str, Any]) -> "LearningProfile":
        values = {**self.values, **dict(overrides)}
        validate_profile(values)
        return LearningProfile(values)


def validate_profile(values: Mapping[str, Any]) -> None:
    missing = REQUIRED_KEYS - set(values)
    if missing:
        raise ValueError(f"profile missing required keys: {sorted(missing)}")
    threshold = float(values["chapter_pass_threshold"])
    if not 0 < threshold <= 100:
        raise ValueError("chapter_pass_threshold must be between 0 and 100")
    if values["past_exam_policy"] not in {"exam_only", "allow_reference", "disabled"}:
        raise ValueError("unsupported past_exam_policy")
    if values["ui_preference"] not in {"interactive_first", "text_first", "auto"}:
        raise ValueError("unsupported ui_preference")


def load_profile(path: str | Path) -> LearningProfile:
    values = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(values, dict):
        raise ValueError("profile must be a JSON object")
    validate_profile(values)
    return LearningProfile(values)
