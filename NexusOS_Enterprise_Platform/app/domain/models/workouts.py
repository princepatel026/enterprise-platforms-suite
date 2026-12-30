"""Domain entity and value rules for Workout Logger (workouts)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('planned', 'completed', 'skipped', 'pr_day')
MODULE_KEY: str = "workouts"
MODULE_TITLE: str = "Workout Logger"
MODULE_GROUP: str = "Wellness"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class WorkoutLog:
    """Core domain aggregate for the Workout Logger module.

    Tracks primary identity, categorization, workflow status, primary metric
    (volume_kg), secondary metric (sets_completed), target threshold (target_volume_kg), and priority.
    """

    name: str
    category: str = "general"
    status: str = "planned"
    volume_kg: int = 0
    sets_completed: int = 0
    target_volume_kg: int = 2000
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of volume_kg relative to target_volume_kg."""
        if self.target_volume_kg <= 0:
            return 0.0
        return round(min(100.0, (self.volume_kg / self.target_volume_kg) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of volume_kg relative to target_volume_kg."""
        if self.target_volume_kg <= 0:
            return 0.0
        return round((self.volume_kg / self.target_volume_kg) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when volume_kg meets or exceeds target_volume_kg."""
        return self.volume_kg >= self.target_volume_kg

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit target_volume_kg."""
        return max(0, self.target_volume_kg - self.volume_kg)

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
                f"Invalid status '{new_status}' for WorkoutLog. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment volume_kg by delta and clamp at zero."""
        updated = self.volume_kg + delta
        if updated < 0:
            raise ValueError("volume_kg cannot become negative.")
        self.volume_kg = updated
        self.touch()
        return self.volume_kg

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "volume_kg": self.volume_kg,
            "sets_completed": self.sets_completed,
            "target_volume_kg": self.target_volume_kg,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
