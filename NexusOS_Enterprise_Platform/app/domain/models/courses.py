"""Domain entity and value rules for Course Progress Tracker (courses)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('enrolled', 'in_progress', 'completed', 'paused')
MODULE_KEY: str = "courses"
MODULE_TITLE: str = "Course Progress Tracker"
MODULE_GROUP: str = "Learning"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class CourseRecord:
    """Core domain aggregate for the Course Progress Tracker module.

    Tracks primary identity, categorization, workflow status, primary metric
    (lessons_done), secondary metric (hours_spent), target threshold (lessons_total), and priority.
    """

    name: str
    category: str = "general"
    status: str = "enrolled"
    lessons_done: int = 0
    hours_spent: int = 0
    lessons_total: int = 20
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of lessons_done relative to lessons_total."""
        if self.lessons_total <= 0:
            return 0.0
        return round(min(100.0, (self.lessons_done / self.lessons_total) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of lessons_done relative to lessons_total."""
        if self.lessons_total <= 0:
            return 0.0
        return round((self.lessons_done / self.lessons_total) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when lessons_done meets or exceeds lessons_total."""
        return self.lessons_done >= self.lessons_total

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit lessons_total."""
        return max(0, self.lessons_total - self.lessons_done)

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
                f"Invalid status '{new_status}' for CourseRecord. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment lessons_done by delta and clamp at zero."""
        updated = self.lessons_done + delta
        if updated < 0:
            raise ValueError("lessons_done cannot become negative.")
        self.lessons_done = updated
        self.touch()
        return self.lessons_done

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "lessons_done": self.lessons_done,
            "hours_spent": self.hours_spent,
            "lessons_total": self.lessons_total,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
