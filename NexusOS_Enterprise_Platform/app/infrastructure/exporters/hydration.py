"""CSV, JSON, and Markdown exporters for the Hydration Tracker module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.hydration import HydrationLog

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "amount_ml",
    "electrolyte_score",
    "daily_goal_ml",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[HydrationLog]) -> str:
    """Render HydrationLog records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[HydrationLog]) -> str:
    """Render HydrationLog records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[HydrationLog]) -> str:
    """Render HydrationLog records as a GitHub-flavored Markdown table."""
    lines = [
        "# Hydration Tracker Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Amount (ml) | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.amount_ml} | {item.daily_goal_ml} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
