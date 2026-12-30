"""Business-rule validators for the Recipe Manager module."""
from __future__ import annotations

from app.core.exceptions import ValidationError
from app.core.security import sanitize_text
from app.domain.models.recipes import ALLOWED_STATUSES, RecipeItem


VALID_SORT_FIELDS: tuple[str, ...] = (
    "id",
    "name",
    "category",
    "status",
    "times_cooked",
    "servings",
    "prep_minutes",
    "priority",
    "created_at",
    "updated_at",
)


class RecipeItemValidator:
    """Enforces domain invariants and input hygiene for RecipeItem."""

    @staticmethod
    def validate_entity(item: RecipeItem) -> RecipeItem:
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
                f"Status '{item.status}' is not valid for Recipe Manager.",
                details={"allowed": list(ALLOWED_STATUSES)},
            )
        if item.times_cooked < 0:
            raise ValidationError("times_cooked cannot be negative.")
        if item.servings < 0:
            raise ValidationError("servings cannot be negative.")
        if item.prep_minutes <= 0:
            raise ValidationError("prep_minutes must be positive.")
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
