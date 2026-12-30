"""Business-rule validators for the Project Portfolio module."""
from __future__ import annotations

from app.core.exceptions import ValidationError
from app.core.security import sanitize_text
from app.domain.models.projects import ALLOWED_STATUSES, ProjectRecord


VALID_SORT_FIELDS: tuple[str, ...] = (
    "id",
    "name",
    "category",
    "status",
    "progress_pct",
    "team_size",
    "target_pct",
    "priority",
    "created_at",
    "updated_at",
)


class ProjectRecordValidator:
    """Enforces domain invariants and input hygiene for ProjectRecord."""

    @staticmethod
    def validate_entity(item: ProjectRecord) -> ProjectRecord:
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
                f"Status '{item.status}' is not valid for Project Portfolio.",
                details={"allowed": list(ALLOWED_STATUSES)},
            )
        if item.progress_pct < 0:
            raise ValidationError("progress_pct cannot be negative.")
        if item.team_size < 0:
            raise ValidationError("team_size cannot be negative.")
        if item.target_pct <= 0:
            raise ValidationError("target_pct must be positive.")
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
