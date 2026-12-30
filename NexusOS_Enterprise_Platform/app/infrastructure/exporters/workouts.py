"""CSV, JSON, and Markdown exporters for the Workout Logger module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.workouts import WorkoutLog

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "volume_kg",
    "sets_completed",
    "target_volume_kg",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[WorkoutLog]) -> str:
    """Render WorkoutLog records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[WorkoutLog]) -> str:
    """Render WorkoutLog records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[WorkoutLog]) -> str:
    """Render WorkoutLog records as a GitHub-flavored Markdown table."""
    lines = [
        "# Workout Logger Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Volume (kg) | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.volume_kg} | {item.target_volume_kg} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
