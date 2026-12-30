"""Domain entity and value rules for Reading Tracker (reading)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('to_read', 'reading', 'finished', 'dropped')
MODULE_KEY: str = "reading"
MODULE_TITLE: str = "Reading Tracker"
MODULE_GROUP: str = "Productivity"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class BookRecord:
    """Core domain aggregate for the Reading Tracker module.

    Tracks primary identity, categorization, workflow status, primary metric
    (pages_read), secondary metric (rating), target threshold (total_pages), and priority.
    """

    name: str
    category: str = "general"
    status: str = "to_read"
    pages_read: int = 0
    rating: int = 0
    total_pages: int = 300
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of pages_read relative to total_pages."""
        if self.total_pages <= 0:
            return 0.0
        return round(min(100.0, (self.pages_read / self.total_pages) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of pages_read relative to total_pages."""
        if self.total_pages <= 0:
            return 0.0
        return round((self.pages_read / self.total_pages) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when pages_read meets or exceeds total_pages."""
        return self.pages_read >= self.total_pages

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit total_pages."""
        return max(0, self.total_pages - self.pages_read)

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
                f"Invalid status '{new_status}' for BookRecord. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment pages_read by delta and clamp at zero."""
        updated = self.pages_read + delta
        if updated < 0:
            raise ValueError("pages_read cannot become negative.")
        self.pages_read = updated
        self.touch()
        return self.pages_read

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "pages_read": self.pages_read,
            "rating": self.rating,
            "total_pages": self.total_pages,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
