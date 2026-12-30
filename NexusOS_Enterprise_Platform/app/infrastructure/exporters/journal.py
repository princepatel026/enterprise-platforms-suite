"""CSV, JSON, and Markdown exporters for the Daily Journal module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.journal import JournalEntry

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "word_count",
    "mood_score",
    "target_words",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[JournalEntry]) -> str:
    """Render JournalEntry records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[JournalEntry]) -> str:
    """Render JournalEntry records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[JournalEntry]) -> str:
    """Render JournalEntry records as a GitHub-flavored Markdown table."""
    lines = [
        "# Daily Journal Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Words | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.word_count} | {item.target_words} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
