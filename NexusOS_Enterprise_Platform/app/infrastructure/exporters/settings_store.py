"""CSV, JSON, and Markdown exporters for the Workspace Settings module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.settings_store import WorkspaceSetting

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "version_num",
    "change_count",
    "rollout_pct",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[WorkspaceSetting]) -> str:
    """Render WorkspaceSetting records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[WorkspaceSetting]) -> str:
    """Render WorkspaceSetting records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[WorkspaceSetting]) -> str:
    """Render WorkspaceSetting records as a GitHub-flavored Markdown table."""
    lines = [
        "# Workspace Settings Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Version | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.version_num} | {item.rollout_pct} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
