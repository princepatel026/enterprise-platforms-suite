"""Domain entity and value rules for Inventory Registry (inventory)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('in_stock', 'low_stock', 'out_of_stock', 'ordered')
MODULE_KEY: str = "inventory"
MODULE_TITLE: str = "Inventory Registry"
MODULE_GROUP: str = "Operations"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class InventoryItem:
    """Core domain aggregate for the Inventory Registry module.

    Tracks primary identity, categorization, workflow status, primary metric
    (quantity), secondary metric (unit_cost_cents), target threshold (reorder_level), and priority.
    """

    name: str
    category: str = "general"
    status: str = "in_stock"
    quantity: int = 0
    unit_cost_cents: int = 0
    reorder_level: int = 10
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of quantity relative to reorder_level."""
        if self.reorder_level <= 0:
            return 0.0
        return round(min(100.0, (self.quantity / self.reorder_level) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of quantity relative to reorder_level."""
        if self.reorder_level <= 0:
            return 0.0
        return round((self.quantity / self.reorder_level) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when quantity meets or exceeds reorder_level."""
        return self.quantity >= self.reorder_level

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit reorder_level."""
        return max(0, self.reorder_level - self.quantity)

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
                f"Invalid status '{new_status}' for InventoryItem. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment quantity by delta and clamp at zero."""
        updated = self.quantity + delta
        if updated < 0:
            raise ValueError("quantity cannot become negative.")
        self.quantity = updated
        self.touch()
        return self.quantity

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "quantity": self.quantity,
            "unit_cost_cents": self.unit_cost_cents,
            "reorder_level": self.reorder_level,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
