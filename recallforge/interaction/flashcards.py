"""Anki-style active-recall cards with deterministic scheduling suggestions."""

from __future__ import annotations

import csv
import io
from dataclasses import asdict, dataclass, field
from datetime import date, timedelta
from typing import Iterable


@dataclass
class Flashcard:
    card_id: str
    front: str
    back: str
    topic_id: str = ""
    card_type: str = "concept"
    evidence_refs: list[str] = field(default_factory=list)
    interval_days: int = 0
    repetitions: int = 0
    ease: float = 2.5
    due_date: str | None = None
    last_rating: str | None = None

    def rate(self, rating: str, *, today: date | None = None) -> "Flashcard":
        if rating not in {"again", "hard", "good", "easy"}:
            raise ValueError("rating must be again, hard, good, or easy")
        today = today or date.today()
        self.last_rating = rating
        if rating == "again":
            self.interval_days = 1
            self.repetitions = 0
            self.ease = max(1.3, self.ease - 0.2)
        else:
            self.repetitions += 1
            multiplier = {"hard": 1.2, "good": max(1.5, self.ease), "easy": max(2.0, self.ease + 0.35)}[rating]
            self.interval_days = max(1, round(max(1, self.interval_days) * multiplier))
            self.ease = max(1.3, self.ease + {"hard": -0.15, "good": 0.0, "easy": 0.15}[rating])
        self.due_date = (today + timedelta(days=self.interval_days)).isoformat()
        return self

    def to_dict(self) -> dict:
        return asdict(self)


def export_tsv(cards: Iterable[Flashcard]) -> str:
    output = io.StringIO()
    writer = csv.writer(output, delimiter="\t", lineterminator="\n")
    writer.writerow(["front", "back", "tags"])
    for card in cards:
        tags = " ".join(filter(None, ["recallforge", card.card_type, card.topic_id]))
        writer.writerow([card.front, card.back, tags])
    return output.getvalue()


def due_cards(cards: Iterable[Flashcard], *, today: date | None = None) -> list[Flashcard]:
    today = today or date.today()
    return [card for card in cards if card.due_date is None or date.fromisoformat(card.due_date) <= today]
