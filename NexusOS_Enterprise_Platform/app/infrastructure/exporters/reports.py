"""CSV, JSON, and Markdown exporters for the Reports Engine module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.reports import ReportSpec

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "rows_generated",
    "run_count",
    "schedule_days",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[ReportSpec]) -> str:
    """Render ReportSpec records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[ReportSpec]) -> str:
    """Render ReportSpec records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[ReportSpec]) -> str:
    """Render ReportSpec records as a GitHub-flavored Markdown table."""
    lines = [
        "# Reports Engine Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Rows Exported | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.rows_generated} | {item.schedule_days} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
