"""Domain entity and value rules for Pomodoro Focus Sessions (pomodoro)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('planned', 'running', 'completed', 'cancelled')
MODULE_KEY: str = "pomodoro"
MODULE_TITLE: str = "Pomodoro Focus Sessions"
MODULE_GROUP: str = "Productivity"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class FocusSession:
    """Core domain aggregate for the Pomodoro Focus Sessions module.

    Tracks primary identity, categorization, workflow status, primary metric
    (duration_minutes), secondary metric (interruptions), target threshold (target_minutes), and priority.
    """

    name: str
    category: str = "general"
    status: str = "planned"
    duration_minutes: int = 0
    interruptions: int = 0
    target_minutes: int = 25
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of duration_minutes relative to target_minutes."""
        if self.target_minutes <= 0:
            return 0.0
        return round(min(100.0, (self.duration_minutes / self.target_minutes) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of duration_minutes relative to target_minutes."""
        if self.target_minutes <= 0:
            return 0.0
        return round((self.duration_minutes / self.target_minutes) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when duration_minutes meets or exceeds target_minutes."""
        return self.duration_minutes >= self.target_minutes

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit target_minutes."""
        return max(0, self.target_minutes - self.duration_minutes)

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
                f"Invalid status '{new_status}' for FocusSession. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment duration_minutes by delta and clamp at zero."""
        updated = self.duration_minutes + delta
        if updated < 0:
            raise ValueError("duration_minutes cannot become negative.")
        self.duration_minutes = updated
        self.touch()
        return self.duration_minutes

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "duration_minutes": self.duration_minutes,
            "interruptions": self.interruptions,
            "target_minutes": self.target_minutes,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
