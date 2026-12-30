"""CSV, JSON, and Markdown exporters for the Support Helpdesk module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.tickets import SupportTicket

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "response_minutes",
    "comments_count",
    "sla_minutes",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[SupportTicket]) -> str:
    """Render SupportTicket records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[SupportTicket]) -> str:
    """Render SupportTicket records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[SupportTicket]) -> str:
    """Render SupportTicket records as a GitHub-flavored Markdown table."""
    lines = [
        "# Support Helpdesk Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Response (min) | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.response_minutes} | {item.sla_minutes} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
