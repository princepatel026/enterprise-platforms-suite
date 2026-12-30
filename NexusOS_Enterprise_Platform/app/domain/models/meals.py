"""Domain entity and value rules for Meal & Nutrition Log (meals)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('planned', 'logged', 'balanced', 'cheat')
MODULE_KEY: str = "meals"
MODULE_TITLE: str = "Meal & Nutrition Log"
MODULE_GROUP: str = "Wellness"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class MealLog:
    """Core domain aggregate for the Meal & Nutrition Log module.

    Tracks primary identity, categorization, workflow status, primary metric
    (calories), secondary metric (protein_grams), target threshold (target_calories), and priority.
    """

    name: str
    category: str = "general"
    status: str = "planned"
    calories: int = 0
    protein_grams: int = 0
    target_calories: int = 600
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of calories relative to target_calories."""
        if self.target_calories <= 0:
            return 0.0
        return round(min(100.0, (self.calories / self.target_calories) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of calories relative to target_calories."""
        if self.target_calories <= 0:
            return 0.0
        return round((self.calories / self.target_calories) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when calories meets or exceeds target_calories."""
        return self.calories >= self.target_calories

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit target_calories."""
        return max(0, self.target_calories - self.calories)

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
                f"Invalid status '{new_status}' for MealLog. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment calories by delta and clamp at zero."""
        updated = self.calories + delta
        if updated < 0:
            raise ValueError("calories cannot become negative.")
        self.calories = updated
        self.touch()
        return self.calories

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "calories": self.calories,
            "protein_grams": self.protein_grams,
            "target_calories": self.target_calories,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
