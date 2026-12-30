"""Business-rule validators for the Course Progress Tracker module."""
from __future__ import annotations

from app.core.exceptions import ValidationError
from app.core.security import sanitize_text
from app.domain.models.courses import ALLOWED_STATUSES, CourseRecord


VALID_SORT_FIELDS: tuple[str, ...] = (
    "id",
    "name",
    "category",
    "status",
    "lessons_done",
    "hours_spent",
    "lessons_total",
    "priority",
    "created_at",
    "updated_at",
)


class CourseRecordValidator:
    """Enforces domain invariants and input hygiene for CourseRecord."""

    @staticmethod
    def validate_entity(item: CourseRecord) -> CourseRecord:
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
                f"Status '{item.status}' is not valid for Course Progress Tracker.",
                details={"allowed": list(ALLOWED_STATUSES)},
            )
        if item.lessons_done < 0:
            raise ValidationError("lessons_done cannot be negative.")
        if item.hours_spent < 0:
            raise ValidationError("hours_spent cannot be negative.")
        if item.lessons_total <= 0:
            raise ValidationError("lessons_total must be positive.")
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
