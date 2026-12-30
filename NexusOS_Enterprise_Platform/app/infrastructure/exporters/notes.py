"""CSV, JSON, and Markdown exporters for the Knowledge Notes module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.notes import Note

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "word_count",
    "revision_count",
    "target_words",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[Note]) -> str:
    """Render Note records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[Note]) -> str:
    """Render Note records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[Note]) -> str:
    """Render Note records as a GitHub-flavored Markdown table."""
    lines = [
        "# Knowledge Notes Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Word Count | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.word_count} | {item.target_words} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
