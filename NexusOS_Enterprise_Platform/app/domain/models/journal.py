"""Domain entity and value rules for Daily Journal (journal)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('draft', 'published', 'pinned', 'archived')
MODULE_KEY: str = "journal"
MODULE_TITLE: str = "Daily Journal"
MODULE_GROUP: str = "Productivity"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class JournalEntry:
    """Core domain aggregate for the Daily Journal module.

    Tracks primary identity, categorization, workflow status, primary metric
    (word_count), secondary metric (mood_score), target threshold (target_words), and priority.
    """

    name: str
    category: str = "general"
    status: str = "draft"
    word_count: int = 0
    mood_score: int = 0
    target_words: int = 300
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of word_count relative to target_words."""
        if self.target_words <= 0:
            return 0.0
        return round(min(100.0, (self.word_count / self.target_words) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of word_count relative to target_words."""
        if self.target_words <= 0:
            return 0.0
        return round((self.word_count / self.target_words) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when word_count meets or exceeds target_words."""
        return self.word_count >= self.target_words

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit target_words."""
        return max(0, self.target_words - self.word_count)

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
                f"Invalid status '{new_status}' for JournalEntry. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment word_count by delta and clamp at zero."""
        updated = self.word_count + delta
        if updated < 0:
            raise ValueError("word_count cannot become negative.")
        self.word_count = updated
        self.touch()
        return self.word_count

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "word_count": self.word_count,
            "mood_score": self.mood_score,
            "target_words": self.target_words,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
