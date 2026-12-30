"""CSV, JSON, and Markdown exporters for the Goal & Milestone Planner module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.goals import Goal

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "milestones_done",
    "confidence_score",
    "milestones_total",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[Goal]) -> str:
    """Render Goal records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[Goal]) -> str:
    """Render Goal records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[Goal]) -> str:
    """Render Goal records as a GitHub-flavored Markdown table."""
    lines = [
        "# Goal & Milestone Planner Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Milestones Done | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.milestones_done} | {item.milestones_total} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
