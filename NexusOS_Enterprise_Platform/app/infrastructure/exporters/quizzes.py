"""CSV, JSON, and Markdown exporters for the Quiz Bank module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.quizzes import QuizRecord

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "score_pct",
    "attempts",
    "pass_pct",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[QuizRecord]) -> str:
    """Render QuizRecord records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[QuizRecord]) -> str:
    """Render QuizRecord records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[QuizRecord]) -> str:
    """Render QuizRecord records as a GitHub-flavored Markdown table."""
    lines = [
        "# Quiz Bank Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Score (%) | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.score_pct} | {item.pass_pct} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
