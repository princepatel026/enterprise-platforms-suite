"""Domain entity and value rules for Expense Tracker (expenses)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('pending', 'approved', 'reimbursed', 'rejected')
MODULE_KEY: str = "expenses"
MODULE_TITLE: str = "Expense Tracker"
MODULE_GROUP: str = "Finance"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Expense:
    """Core domain aggregate for the Expense Tracker module.

    Tracks primary identity, categorization, workflow status, primary metric
    (amount_cents), secondary metric (tax_percent), target threshold (budget_cents), and priority.
    """

    name: str
    category: str = "general"
    status: str = "pending"
    amount_cents: int = 0
    tax_percent: int = 0
    budget_cents: int = 50000
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of amount_cents relative to budget_cents."""
        if self.budget_cents <= 0:
            return 0.0
        return round(min(100.0, (self.amount_cents / self.budget_cents) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of amount_cents relative to budget_cents."""
        if self.budget_cents <= 0:
            return 0.0
        return round((self.amount_cents / self.budget_cents) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when amount_cents meets or exceeds budget_cents."""
        return self.amount_cents >= self.budget_cents

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit budget_cents."""
        return max(0, self.budget_cents - self.amount_cents)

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
                f"Invalid status '{new_status}' for Expense. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment amount_cents by delta and clamp at zero."""
        updated = self.amount_cents + delta
        if updated < 0:
            raise ValueError("amount_cents cannot become negative.")
        self.amount_cents = updated
        self.touch()
        return self.amount_cents

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "amount_cents": self.amount_cents,
            "tax_percent": self.tax_percent,
            "budget_cents": self.budget_cents,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
