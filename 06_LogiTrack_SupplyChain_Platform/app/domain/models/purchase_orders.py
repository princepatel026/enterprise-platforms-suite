"""Domain entity and value rules for Purchase Orders (purchase_orders)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('planned', 'active', 'review', 'completed')
MODULE_KEY: str = "purchase_orders"
MODULE_TITLE: str = "Purchase Orders"
MODULE_GROUP: str = "Procurement"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class PurchaseOrder:
    """Core domain aggregate for the Purchase Orders module.

    Tracks primary identity, categorization, workflow status, primary metric
    (metric_value), secondary metric (secondary_value), target threshold (target_value), and priority.
    """

    name: str
    category: str = "general"
    status: str = "planned"
    metric_value: int = 0
    secondary_value: int = 0
    target_value: int = 54
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of metric_value relative to target_value."""
        if self.target_value <= 0:
            return 0.0
        return round(min(100.0, (self.metric_value / self.target_value) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of metric_value relative to target_value."""
        if self.target_value <= 0:
            return 0.0
        return round((self.metric_value / self.target_value) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when metric_value meets or exceeds target_value."""
        return self.metric_value >= self.target_value

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit target_value."""
        return max(0, self.target_value - self.metric_value)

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
                f"Invalid status '{new_status}' for PurchaseOrder. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment metric_value by delta and clamp at zero."""
        updated = self.metric_value + delta
        if updated < 0:
            raise ValueError("metric_value cannot become negative.")
        self.metric_value = updated
        self.touch()
        return self.metric_value

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "metric_value": self.metric_value,
            "secondary_value": self.secondary_value,
            "target_value": self.target_value,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
