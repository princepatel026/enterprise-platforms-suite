"""Domain entity and value rules for Bookmark Vault (bookmarks)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('inbox', 'verified', 'favorite', 'archived')
MODULE_KEY: str = "bookmarks"
MODULE_TITLE: str = "Bookmark Vault"
MODULE_GROUP: str = "Productivity"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Bookmark:
    """Core domain aggregate for the Bookmark Vault module.

    Tracks primary identity, categorization, workflow status, primary metric
    (click_count), secondary metric (quality_rating), target threshold (review_days), and priority.
    """

    name: str
    category: str = "general"
    status: str = "inbox"
    click_count: int = 0
    quality_rating: int = 0
    review_days: int = 30
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of click_count relative to review_days."""
        if self.review_days <= 0:
            return 0.0
        return round(min(100.0, (self.click_count / self.review_days) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of click_count relative to review_days."""
        if self.review_days <= 0:
            return 0.0
        return round((self.click_count / self.review_days) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when click_count meets or exceeds review_days."""
        return self.click_count >= self.review_days

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit review_days."""
        return max(0, self.review_days - self.click_count)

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
                f"Invalid status '{new_status}' for Bookmark. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment click_count by delta and clamp at zero."""
        updated = self.click_count + delta
        if updated < 0:
            raise ValueError("click_count cannot become negative.")
        self.click_count = updated
        self.touch()
        return self.click_count

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "click_count": self.click_count,
            "quality_rating": self.quality_rating,
            "review_days": self.review_days,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
