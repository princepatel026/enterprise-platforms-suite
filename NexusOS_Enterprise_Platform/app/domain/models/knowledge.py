"""Domain entity and value rules for Knowledge Base (knowledge)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('draft', 'reviewed', 'published', 'archived')
MODULE_KEY: str = "knowledge"
MODULE_TITLE: str = "Knowledge Base"
MODULE_GROUP: str = "Knowledge"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Article:
    """Core domain aggregate for the Knowledge Base module.

    Tracks primary identity, categorization, workflow status, primary metric
    (view_count), secondary metric (helpful_votes), target threshold (target_views), and priority.
    """

    name: str
    category: str = "general"
    status: str = "draft"
    view_count: int = 0
    helpful_votes: int = 0
    target_views: int = 100
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of view_count relative to target_views."""
        if self.target_views <= 0:
            return 0.0
        return round(min(100.0, (self.view_count / self.target_views) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of view_count relative to target_views."""
        if self.target_views <= 0:
            return 0.0
        return round((self.view_count / self.target_views) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when view_count meets or exceeds target_views."""
        return self.view_count >= self.target_views

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit target_views."""
        return max(0, self.target_views - self.view_count)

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
                f"Invalid status '{new_status}' for Article. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment view_count by delta and clamp at zero."""
        updated = self.view_count + delta
        if updated < 0:
            raise ValueError("view_count cannot become negative.")
        self.view_count = updated
        self.touch()
        return self.view_count

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "view_count": self.view_count,
            "helpful_votes": self.helpful_votes,
            "target_views": self.target_views,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
