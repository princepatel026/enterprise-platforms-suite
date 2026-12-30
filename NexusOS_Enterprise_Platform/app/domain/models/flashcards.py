"""Domain entity and value rules for Flashcard Decks (flashcards)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('new', 'studying', 'mastered', 'archived')
MODULE_KEY: str = "flashcards"
MODULE_TITLE: str = "Flashcard Decks"
MODULE_GROUP: str = "Learning"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class FlashcardDeck:
    """Core domain aggregate for the Flashcard Decks module.

    Tracks primary identity, categorization, workflow status, primary metric
    (cards_mastered), secondary metric (reviews_done), target threshold (cards_total), and priority.
    """

    name: str
    category: str = "general"
    status: str = "new"
    cards_mastered: int = 0
    reviews_done: int = 0
    cards_total: int = 50
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of cards_mastered relative to cards_total."""
        if self.cards_total <= 0:
            return 0.0
        return round(min(100.0, (self.cards_mastered / self.cards_total) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of cards_mastered relative to cards_total."""
        if self.cards_total <= 0:
            return 0.0
        return round((self.cards_mastered / self.cards_total) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when cards_mastered meets or exceeds cards_total."""
        return self.cards_mastered >= self.cards_total

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit cards_total."""
        return max(0, self.cards_total - self.cards_mastered)

    def parsed_tags(self) -> list[str]:
        """Parse comma-separated tags into normalized lowercase tokens."""
        return [t.strip().lower() for t in self.tags.split(",") if t.strip()]

    def has_tag(self, tag: str) -> bool:
        """Check whether the given tag is attached to this entity."""
        return tag.strip().lower() in self.parsed_tags()

    def touch(self) -> None:
        """Update modification timestamp to current UTC time."""
        self.updated_at = _utc_now()

    def transition_status(self, new_status: str) -> None:
        """Transition entity status if valid."""
        normalized = new_status.strip().lower()
        if normalized not in ALLOWED_STATUSES:
            raise ValueError(
                f"Invalid status '{new_status}' for FlashcardDeck. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment cards_mastered by delta and clamp at zero."""
        updated = self.cards_mastered + delta
        if updated < 0:
            raise ValueError("cards_mastered cannot become negative.")
        self.cards_mastered = updated
        self.touch()
        return self.cards_mastered

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "cards_mastered": self.cards_mastered,
            "reviews_done": self.reviews_done,
            "cards_total": self.cards_total,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
