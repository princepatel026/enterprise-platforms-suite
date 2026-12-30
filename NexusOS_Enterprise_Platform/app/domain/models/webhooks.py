"""Domain entity and value rules for Webhook Manager (webhooks)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('active', 'paused', 'failing', 'disabled')
MODULE_KEY: str = "webhooks"
MODULE_TITLE: str = "Webhook Manager"
MODULE_GROUP: str = "Platform"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class WebhookSub:
    """Core domain aggregate for the Webhook Manager module.

    Tracks primary identity, categorization, workflow status, primary metric
    (deliveries), secondary metric (failures), target threshold (max_retries), and priority.
    """

    name: str
    category: str = "general"
    status: str = "active"
    deliveries: int = 0
    failures: int = 0
    max_retries: int = 5
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of deliveries relative to max_retries."""
        if self.max_retries <= 0:
            return 0.0
        return round(min(100.0, (self.deliveries / self.max_retries) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of deliveries relative to max_retries."""
        if self.max_retries <= 0:
            return 0.0
        return round((self.deliveries / self.max_retries) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when deliveries meets or exceeds max_retries."""
        return self.deliveries >= self.max_retries

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit max_retries."""
        return max(0, self.max_retries - self.deliveries)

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
                f"Invalid status '{new_status}' for WebhookSub. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment deliveries by delta and clamp at zero."""
        updated = self.deliveries + delta
        if updated < 0:
            raise ValueError("deliveries cannot become negative.")
        self.deliveries = updated
        self.touch()
        return self.deliveries

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "deliveries": self.deliveries,
            "failures": self.failures,
            "max_retries": self.max_retries,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
