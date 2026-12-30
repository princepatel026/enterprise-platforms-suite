"""Domain entity and value rules for Goal & Milestone Planner (goals)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('planned', 'in_progress', 'achieved', 'paused')
MODULE_KEY: str = "goals"
MODULE_TITLE: str = "Goal & Milestone Planner"
MODULE_GROUP: str = "Productivity"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Goal:
    """Core domain aggregate for the Goal & Milestone Planner module.

    Tracks primary identity, categorization, workflow status, primary metric
    (milestones_done), secondary metric (confidence_score), target threshold (milestones_total), and priority.
    """

    name: str
    category: str = "general"
    status: str = "planned"
    milestones_done: int = 0
    confidence_score: int = 0
    milestones_total: int = 5
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of milestones_done relative to milestones_total."""
        if self.milestones_total <= 0:
            return 0.0
        return round(min(100.0, (self.milestones_done / self.milestones_total) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of milestones_done relative to milestones_total."""
        if self.milestones_total <= 0:
            return 0.0
        return round((self.milestones_done / self.milestones_total) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when milestones_done meets or exceeds milestones_total."""
        return self.milestones_done >= self.milestones_total

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit milestones_total."""
        return max(0, self.milestones_total - self.milestones_done)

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
                f"Invalid status '{new_status}' for Goal. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment milestones_done by delta and clamp at zero."""
        updated = self.milestones_done + delta
        if updated < 0:
            raise ValueError("milestones_done cannot become negative.")
        self.milestones_done = updated
        self.touch()
        return self.milestones_done

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "milestones_done": self.milestones_done,
            "confidence_score": self.confidence_score,
            "milestones_total": self.milestones_total,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
