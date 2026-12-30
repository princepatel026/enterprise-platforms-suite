"""Business-rule validators for the Budget Planner module."""
from __future__ import annotations

from app.core.exceptions import ValidationError
from app.core.security import sanitize_text
from app.domain.models.budgets import ALLOWED_STATUSES, BudgetPlan


VALID_SORT_FIELDS: tuple[str, ...] = (
    "id",
    "name",
    "category",
    "status",
    "spent_cents",
    "rollover_cents",
    "limit_cents",
    "priority",
    "created_at",
    "updated_at",
)


class BudgetPlanValidator:
    """Enforces domain invariants and input hygiene for BudgetPlan."""

    @staticmethod
    def validate_entity(item: BudgetPlan) -> BudgetPlan:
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
                f"Status '{item.status}' is not valid for Budget Planner.",
                details={"allowed": list(ALLOWED_STATUSES)},
            )
        if item.spent_cents < 0:
            raise ValidationError("spent_cents cannot be negative.")
        if item.rollover_cents < 0:
            raise ValidationError("rollover_cents cannot be negative.")
        if item.limit_cents <= 0:
            raise ValidationError("limit_cents must be positive.")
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
