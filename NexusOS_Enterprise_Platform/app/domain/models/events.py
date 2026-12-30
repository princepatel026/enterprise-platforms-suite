"""Domain entity and value rules for Event RSVP Manager (events)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('planned', 'open', 'full', 'completed')
MODULE_KEY: str = "events"
MODULE_TITLE: str = "Event RSVP Manager"
MODULE_GROUP: str = "Operations"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class EventRecord:
    """Core domain aggregate for the Event RSVP Manager module.

    Tracks primary identity, categorization, workflow status, primary metric
    (rsvp_count), secondary metric (waitlist_count), target threshold (capacity), and priority.
    """

    name: str
    category: str = "general"
    status: str = "planned"
    rsvp_count: int = 0
    waitlist_count: int = 0
    capacity: int = 50
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of rsvp_count relative to capacity."""
        if self.capacity <= 0:
            return 0.0
        return round(min(100.0, (self.rsvp_count / self.capacity) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of rsvp_count relative to capacity."""
        if self.capacity <= 0:
            return 0.0
        return round((self.rsvp_count / self.capacity) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when rsvp_count meets or exceeds capacity."""
        return self.rsvp_count >= self.capacity

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit capacity."""
        return max(0, self.capacity - self.rsvp_count)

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
                f"Invalid status '{new_status}' for EventRecord. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment rsvp_count by delta and clamp at zero."""
        updated = self.rsvp_count + delta
        if updated < 0:
            raise ValueError("rsvp_count cannot become negative.")
        self.rsvp_count = updated
        self.touch()
        return self.rsvp_count

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "rsvp_count": self.rsvp_count,
            "waitlist_count": self.waitlist_count,
            "capacity": self.capacity,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
