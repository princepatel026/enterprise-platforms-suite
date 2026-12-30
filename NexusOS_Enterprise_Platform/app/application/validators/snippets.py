"""Business-rule validators for the Code Snippet Vault module."""
from __future__ import annotations

from app.core.exceptions import ValidationError
from app.core.security import sanitize_text
from app.domain.models.snippets import ALLOWED_STATUSES, CodeSnippet


VALID_SORT_FIELDS: tuple[str, ...] = (
    "id",
    "name",
    "category",
    "status",
    "use_count",
    "stars",
    "line_count",
    "priority",
    "created_at",
    "updated_at",
)


class CodeSnippetValidator:
    """Enforces domain invariants and input hygiene for CodeSnippet."""

    @staticmethod
    def validate_entity(item: CodeSnippet) -> CodeSnippet:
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
                f"Status '{item.status}' is not valid for Code Snippet Vault.",
                details={"allowed": list(ALLOWED_STATUSES)},
            )
        if item.use_count < 0:
            raise ValidationError("use_count cannot be negative.")
        if item.stars < 0:
            raise ValidationError("stars cannot be negative.")
        if item.line_count <= 0:
            raise ValidationError("line_count must be positive.")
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
