"""Domain entity and value rules for Budget Planner (budgets)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('active', 'warning', 'exceeded', 'closed')
MODULE_KEY: str = "budgets"
MODULE_TITLE: str = "Budget Planner"
MODULE_GROUP: str = "Finance"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class BudgetPlan:
    """Core domain aggregate for the Budget Planner module.

    Tracks primary identity, categorization, workflow status, primary metric
    (spent_cents), secondary metric (rollover_cents), target threshold (limit_cents), and priority.
    """

    name: str
    category: str = "general"
    status: str = "active"
    spent_cents: int = 0
    rollover_cents: int = 0
    limit_cents: int = 50000
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of spent_cents relative to limit_cents."""
        if self.limit_cents <= 0:
            return 0.0
        return round(min(100.0, (self.spent_cents / self.limit_cents) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of spent_cents relative to limit_cents."""
        if self.limit_cents <= 0:
            return 0.0
        return round((self.spent_cents / self.limit_cents) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when spent_cents meets or exceeds limit_cents."""
        return self.spent_cents >= self.limit_cents

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit limit_cents."""
        return max(0, self.limit_cents - self.spent_cents)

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
                f"Invalid status '{new_status}' for BudgetPlan. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment spent_cents by delta and clamp at zero."""
        updated = self.spent_cents + delta
        if updated < 0:
            raise ValueError("spent_cents cannot become negative.")
        self.spent_cents = updated
        self.touch()
        return self.spent_cents

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "spent_cents": self.spent_cents,
            "rollover_cents": self.rollover_cents,
            "limit_cents": self.limit_cents,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
