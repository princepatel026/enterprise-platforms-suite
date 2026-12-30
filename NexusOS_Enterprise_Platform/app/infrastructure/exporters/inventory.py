"""CSV, JSON, and Markdown exporters for the Inventory Registry module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.inventory import InventoryItem

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "quantity",
    "unit_cost_cents",
    "reorder_level",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[InventoryItem]) -> str:
    """Render InventoryItem records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[InventoryItem]) -> str:
    """Render InventoryItem records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[InventoryItem]) -> str:
    """Render InventoryItem records as a GitHub-flavored Markdown table."""
    lines = [
        "# Inventory Registry Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Quantity | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.quantity} | {item.reorder_level} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
