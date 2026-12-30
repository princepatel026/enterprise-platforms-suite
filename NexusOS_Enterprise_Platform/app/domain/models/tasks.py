"""Domain entity and value rules for Kanban Task Board (tasks)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('backlog', 'in_progress', 'review', 'done')
MODULE_KEY: str = "tasks"
MODULE_TITLE: str = "Kanban Task Board"
MODULE_GROUP: str = "Operations"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class TaskItem:
    """Core domain aggregate for the Kanban Task Board module.

    Tracks primary identity, categorization, workflow status, primary metric
    (story_points), secondary metric (subtasks_done), target threshold (estimate_hours), and priority.
    """

    name: str
    category: str = "general"
    status: str = "backlog"
    story_points: int = 0
    subtasks_done: int = 0
    estimate_hours: int = 4
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of story_points relative to estimate_hours."""
        if self.estimate_hours <= 0:
            return 0.0
        return round(min(100.0, (self.story_points / self.estimate_hours) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of story_points relative to estimate_hours."""
        if self.estimate_hours <= 0:
            return 0.0
        return round((self.story_points / self.estimate_hours) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when story_points meets or exceeds estimate_hours."""
        return self.story_points >= self.estimate_hours

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit estimate_hours."""
        return max(0, self.estimate_hours - self.story_points)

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
                f"Invalid status '{new_status}' for TaskItem. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment story_points by delta and clamp at zero."""
        updated = self.story_points + delta
        if updated < 0:
            raise ValueError("story_points cannot become negative.")
        self.story_points = updated
        self.touch()
        return self.story_points

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "story_points": self.story_points,
            "subtasks_done": self.subtasks_done,
            "estimate_hours": self.estimate_hours,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
