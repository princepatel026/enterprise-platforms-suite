"""CSV, JSON, and Markdown exporters for the Uptime Monitor module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.uptime_checks import UptimeCheck

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "latency_ms",
    "checks_passed",
    "sla_ms",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[UptimeCheck]) -> str:
    """Render UptimeCheck records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[UptimeCheck]) -> str:
    """Render UptimeCheck records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[UptimeCheck]) -> str:
    """Render UptimeCheck records as a GitHub-flavored Markdown table."""
    lines = [
        "# Uptime Monitor Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Latency (ms) | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.latency_ms} | {item.sla_ms} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
