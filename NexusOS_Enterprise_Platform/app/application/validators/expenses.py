"""Business-rule validators for the Expense Tracker module."""
from __future__ import annotations

from app.core.exceptions import ValidationError
from app.core.security import sanitize_text
from app.domain.models.expenses import ALLOWED_STATUSES, Expense


VALID_SORT_FIELDS: tuple[str, ...] = (
    "id",
    "name",
    "category",
    "status",
    "amount_cents",
    "tax_percent",
    "budget_cents",
    "priority",
    "created_at",
    "updated_at",
)


class ExpenseValidator:
    """Enforces domain invariants and input hygiene for Expense."""

    @staticmethod
    def validate_entity(item: Expense) -> Expense:
        item.name = sanitize_text(item.name)
        item.category = sanitize_text(item.category).lower()
        item.notes = sanitize_text(item.notes)
        item.tags = sanitize_text(item.tags)
        item.status = item.status.strip().lower()

        if not item.name:
            raise ValidationError("Name cannot be empty.")
        if not item.category:
            raise ValidationError("Category cannot be empty.")
        if item.status not in ALLOWED_STATUSES:
            raise ValidationError(
                f"Status '{item.status}' is not valid for Expense Tracker.",
                details={"allowed": list(ALLOWED_STATUSES)},
            )
        if item.amount_cents < 0:
            raise ValidationError("amount_cents cannot be negative.")
        if item.tax_percent < 0:
            raise ValidationError("tax_percent cannot be negative.")
        if item.budget_cents <= 0:
            raise ValidationError("budget_cents must be positive.")
        if not (1 <= item.priority <= 5):
            raise ValidationError("Priority must be between 1 and 5.")
        return item

    @staticmethod
    def validate_status(status: str) -> str:
        normalized = status.strip().lower()
        if normalized not in ALLOWED_STATUSES:
            raise ValidationError(
                f"Invalid status '{status}'.",
                details={"allowed": list(ALLOWED_STATUSES)},
            )
        return normalized

    @staticmethod
    def validate_sort_field(sort_by: str) -> str:
        field_name = sort_by.strip().lower()
        if field_name not in VALID_SORT_FIELDS:
            raise ValidationError(
                f"Invalid sort field '{sort_by}'.",
                details={"allowed": list(VALID_SORT_FIELDS)},
            )
        return field_name
