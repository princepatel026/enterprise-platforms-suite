"""Domain entity and value rules for Recipe Manager (recipes)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('saved', 'tested', 'favorite', 'retired')
MODULE_KEY: str = "recipes"
MODULE_TITLE: str = "Recipe Manager"
MODULE_GROUP: str = "Lifestyle"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class RecipeItem:
    """Core domain aggregate for the Recipe Manager module.

    Tracks primary identity, categorization, workflow status, primary metric
    (times_cooked), secondary metric (servings), target threshold (prep_minutes), and priority.
    """

    name: str
    category: str = "general"
    status: str = "saved"
    times_cooked: int = 0
    servings: int = 0
    prep_minutes: int = 30
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of times_cooked relative to prep_minutes."""
        if self.prep_minutes <= 0:
            return 0.0
        return round(min(100.0, (self.times_cooked / self.prep_minutes) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of times_cooked relative to prep_minutes."""
        if self.prep_minutes <= 0:
            return 0.0
        return round((self.times_cooked / self.prep_minutes) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when times_cooked meets or exceeds prep_minutes."""
        return self.times_cooked >= self.prep_minutes

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit prep_minutes."""
        return max(0, self.prep_minutes - self.times_cooked)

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
                f"Invalid status '{new_status}' for RecipeItem. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment times_cooked by delta and clamp at zero."""
        updated = self.times_cooked + delta
        if updated < 0:
            raise ValueError("times_cooked cannot become negative.")
        self.times_cooked = updated
        self.touch()
        return self.times_cooked

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "times_cooked": self.times_cooked,
            "servings": self.servings,
            "prep_minutes": self.prep_minutes,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
