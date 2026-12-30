"""Domain entity and value rules for Hydration Tracker (hydration)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('logged', 'on_track', 'goal_met', 'missed')
MODULE_KEY: str = "hydration"
MODULE_TITLE: str = "Hydration Tracker"
MODULE_GROUP: str = "Wellness"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class HydrationLog:
    """Core domain aggregate for the Hydration Tracker module.

    Tracks primary identity, categorization, workflow status, primary metric
    (amount_ml), secondary metric (electrolyte_score), target threshold (daily_goal_ml), and priority.
    """

    name: str
    category: str = "general"
    status: str = "logged"
    amount_ml: int = 0
    electrolyte_score: int = 0
    daily_goal_ml: int = 2500
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of amount_ml relative to daily_goal_ml."""
        if self.daily_goal_ml <= 0:
            return 0.0
        return round(min(100.0, (self.amount_ml / self.daily_goal_ml) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of amount_ml relative to daily_goal_ml."""
        if self.daily_goal_ml <= 0:
            return 0.0
        return round((self.amount_ml / self.daily_goal_ml) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when amount_ml meets or exceeds daily_goal_ml."""
        return self.amount_ml >= self.daily_goal_ml

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit daily_goal_ml."""
        return max(0, self.daily_goal_ml - self.amount_ml)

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
                f"Invalid status '{new_status}' for HydrationLog. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment amount_ml by delta and clamp at zero."""
        updated = self.amount_ml + delta
        if updated < 0:
            raise ValueError("amount_ml cannot become negative.")
        self.amount_ml = updated
        self.touch()
        return self.amount_ml

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "amount_ml": self.amount_ml,
            "electrolyte_score": self.electrolyte_score,
            "daily_goal_ml": self.daily_goal_ml,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
