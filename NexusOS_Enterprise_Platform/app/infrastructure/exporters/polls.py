"""CSV, JSON, and Markdown exporters for the Poll & Voting Tracker module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.polls import PollRecord

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "votes_cast",
    "options_count",
    "target_votes",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[PollRecord]) -> str:
    """Render PollRecord records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[PollRecord]) -> str:
    """Render PollRecord records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[PollRecord]) -> str:
    """Render PollRecord records as a GitHub-flavored Markdown table."""
    lines = [
        "# Poll & Voting Tracker Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Votes Cast | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.votes_cast} | {item.target_votes} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
