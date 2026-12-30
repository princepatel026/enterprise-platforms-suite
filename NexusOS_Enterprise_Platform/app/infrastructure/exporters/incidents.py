"""CSV, JSON, and Markdown exporters for the Incident Response Log module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.incidents import IncidentRecord

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "mttr_minutes",
    "affected_users",
    "sla_minutes",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[IncidentRecord]) -> str:
    """Render IncidentRecord records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[IncidentRecord]) -> str:
    """Render IncidentRecord records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[IncidentRecord]) -> str:
    """Render IncidentRecord records as a GitHub-flavored Markdown table."""
    lines = [
        "# Incident Response Log Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | MTTR (min) | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.mttr_minutes} | {item.sla_minutes} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
