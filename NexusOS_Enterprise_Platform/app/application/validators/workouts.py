"""Business-rule validators for the Workout Logger module."""
from __future__ import annotations

from app.core.exceptions import ValidationError
from app.core.security import sanitize_text
from app.domain.models.workouts import ALLOWED_STATUSES, WorkoutLog


VALID_SORT_FIELDS: tuple[str, ...] = (
    "id",
    "name",
    "category",
    "status",
    "volume_kg",
    "sets_completed",
    "target_volume_kg",
    "priority",
    "created_at",
    "updated_at",
)


class WorkoutLogValidator:
    """Enforces domain invariants and input hygiene for WorkoutLog."""

    @staticmethod
    def validate_entity(item: WorkoutLog) -> WorkoutLog:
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
                f"Status '{item.status}' is not valid for Workout Logger.",
                details={"allowed": list(ALLOWED_STATUSES)},
            )
        if item.volume_kg < 0:
            raise ValidationError("volume_kg cannot be negative.")
        if item.sets_completed < 0:
            raise ValidationError("sets_completed cannot be negative.")
        if item.target_volume_kg <= 0:
            raise ValidationError("target_volume_kg must be positive.")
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
