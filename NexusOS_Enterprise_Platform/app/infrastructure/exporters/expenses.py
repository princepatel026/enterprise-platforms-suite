"""CSV, JSON, and Markdown exporters for the Expense Tracker module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.expenses import Expense

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "amount_cents",
    "tax_percent",
    "budget_cents",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[Expense]) -> str:
    """Render Expense records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[Expense]) -> str:
    """Render Expense records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[Expense]) -> str:
    """Render Expense records as a GitHub-flavored Markdown table."""
    lines = [
        "# Expense Tracker Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Amount (cents) | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.amount_cents} | {item.budget_cents} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
