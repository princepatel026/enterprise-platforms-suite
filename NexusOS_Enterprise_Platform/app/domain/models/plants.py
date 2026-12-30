"""Domain entity and value rules for Plant Care Schedule (plants)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('healthy', 'needs_water', 'recovering', 'dormant')
MODULE_KEY: str = "plants"
MODULE_TITLE: str = "Plant Care Schedule"
MODULE_GROUP: str = "Lifestyle"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class PlantCare:
    """Core domain aggregate for the Plant Care Schedule module.

    Tracks primary identity, categorization, workflow status, primary metric
    (days_since_water), secondary metric (health_score), target threshold (interval_days), and priority.
    """

    name: str
    category: str = "general"
    status: str = "healthy"
    days_since_water: int = 0
    health_score: int = 0
    interval_days: int = 7
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of days_since_water relative to interval_days."""
        if self.interval_days <= 0:
            return 0.0
        return round(min(100.0, (self.days_since_water / self.interval_days) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of days_since_water relative to interval_days."""
        if self.interval_days <= 0:
            return 0.0
        return round((self.days_since_water / self.interval_days) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when days_since_water meets or exceeds interval_days."""
        return self.days_since_water >= self.interval_days

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit interval_days."""
        return max(0, self.interval_days - self.days_since_water)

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
                f"Invalid status '{new_status}' for PlantCare. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment days_since_water by delta and clamp at zero."""
        updated = self.days_since_water + delta
        if updated < 0:
            raise ValueError("days_since_water cannot become negative.")
        self.days_since_water = updated
        self.touch()
        return self.days_since_water

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "days_since_water": self.days_since_water,
            "health_score": self.health_score,
            "interval_days": self.interval_days,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
