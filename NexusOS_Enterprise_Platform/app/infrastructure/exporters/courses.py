"""CSV, JSON, and Markdown exporters for the Course Progress Tracker module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.courses import CourseRecord

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "lessons_done",
    "hours_spent",
    "lessons_total",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[CourseRecord]) -> str:
    """Render CourseRecord records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[CourseRecord]) -> str:
    """Render CourseRecord records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[CourseRecord]) -> str:
    """Render CourseRecord records as a GitHub-flavored Markdown table."""
    lines = [
        "# Course Progress Tracker Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Lessons Done | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.lessons_done} | {item.lessons_total} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
