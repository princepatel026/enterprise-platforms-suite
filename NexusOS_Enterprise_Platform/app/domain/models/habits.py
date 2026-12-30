"""Domain entity and value rules for Habit Tracker (habits)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('active', 'paused', 'archived')
MODULE_KEY: str = "habits"
MODULE_TITLE: str = "Habit Tracker"
MODULE_GROUP: str = "Productivity"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Habit:
    """Core domain aggregate for the Habit Tracker module.

    Tracks primary identity, categorization, workflow status, primary metric
    (streak), secondary metric (best_streak), target threshold (target_per_week), and priority.
    """

    name: str
    category: str = "general"
    status: str = "active"
    streak: int = 0
    best_streak: int = 0
    target_per_week: int = 5
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of streak relative to target_per_week."""
        if self.target_per_week <= 0:
            return 0.0
        return round(min(100.0, (self.streak / self.target_per_week) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of streak relative to target_per_week."""
        if self.target_per_week <= 0:
            return 0.0
        return round((self.streak / self.target_per_week) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when streak meets or exceeds target_per_week."""
        return self.streak >= self.target_per_week

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit target_per_week."""
        return max(0, self.target_per_week - self.streak)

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
                f"Invalid status '{new_status}' for Habit. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment streak by delta and clamp at zero."""
        updated = self.streak + delta
        if updated < 0:
            raise ValueError("streak cannot become negative.")
        self.streak = updated
        self.touch()
        return self.streak

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "streak": self.streak,
            "best_streak": self.best_streak,
            "target_per_week": self.target_per_week,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
