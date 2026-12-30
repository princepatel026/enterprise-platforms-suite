"""Business-rule validators for the Support Helpdesk module."""
from __future__ import annotations

from app.core.exceptions import ValidationError
from app.core.security import sanitize_text
from app.domain.models.tickets import ALLOWED_STATUSES, SupportTicket


VALID_SORT_FIELDS: tuple[str, ...] = (
    "id",
    "name",
    "category",
    "status",
    "response_minutes",
    "comments_count",
    "sla_minutes",
    "priority",
    "created_at",
    "updated_at",
)


class SupportTicketValidator:
    """Enforces domain invariants and input hygiene for SupportTicket."""

    @staticmethod
    def validate_entity(item: SupportTicket) -> SupportTicket:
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
                f"Status '{item.status}' is not valid for Support Helpdesk.",
                details={"allowed": list(ALLOWED_STATUSES)},
            )
        if item.response_minutes < 0:
            raise ValidationError("response_minutes cannot be negative.")
        if item.comments_count < 0:
            raise ValidationError("comments_count cannot be negative.")
        if item.sla_minutes <= 0:
            raise ValidationError("sla_minutes must be positive.")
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
