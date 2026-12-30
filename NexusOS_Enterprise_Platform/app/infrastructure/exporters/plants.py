"""CSV, JSON, and Markdown exporters for the Plant Care Schedule module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.plants import PlantCare

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "days_since_water",
    "health_score",
    "interval_days",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[PlantCare]) -> str:
    """Render PlantCare records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[PlantCare]) -> str:
    """Render PlantCare records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[PlantCare]) -> str:
    """Render PlantCare records as a GitHub-flavored Markdown table."""
    lines = [
        "# Plant Care Schedule Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Days Since Water | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.days_since_water} | {item.interval_days} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
