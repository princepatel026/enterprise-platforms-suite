"""Domain entity and value rules for Notification Center (notifications)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('unread', 'read', 'snoozed', 'dismissed')
MODULE_KEY: str = "notifications"
MODULE_TITLE: str = "Notification Center"
MODULE_GROUP: str = "Platform"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Notification:
    """Core domain aggregate for the Notification Center module.

    Tracks primary identity, categorization, workflow status, primary metric
    (severity), secondary metric (retry_count), target threshold (ttl_hours), and priority.
    """

    name: str
    category: str = "general"
    status: str = "unread"
    severity: int = 0
    retry_count: int = 0
    ttl_hours: int = 48
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of severity relative to ttl_hours."""
        if self.ttl_hours <= 0:
            return 0.0
        return round(min(100.0, (self.severity / self.ttl_hours) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of severity relative to ttl_hours."""
        if self.ttl_hours <= 0:
            return 0.0
        return round((self.severity / self.ttl_hours) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when severity meets or exceeds ttl_hours."""
        return self.severity >= self.ttl_hours

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit ttl_hours."""
        return max(0, self.ttl_hours - self.severity)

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
                f"Invalid status '{new_status}' for Notification. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment severity by delta and clamp at zero."""
        updated = self.severity + delta
        if updated < 0:
            raise ValueError("severity cannot become negative.")
        self.severity = updated
        self.touch()
        return self.severity

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "severity": self.severity,
            "retry_count": self.retry_count,
            "ttl_hours": self.ttl_hours,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
