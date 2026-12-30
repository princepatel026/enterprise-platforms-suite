"""CSV, JSON, and Markdown exporters for the Flashcard Decks module."""
from __future__ import annotations

import csv
import io
import json

from app.domain.models.flashcards import FlashcardDeck

EXPORT_FIELDS: list[str] = [
    "id",
    "name",
    "category",
    "status",
    "cards_mastered",
    "reviews_done",
    "cards_total",
    "priority",
    "notes",
    "tags",
    "progress_percent",
    "is_target_met",
    "created_at",
    "updated_at",
]


def export_csv(items: list[FlashcardDeck]) -> str:
    """Render FlashcardDeck records as RFC-4180 CSV text."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=EXPORT_FIELDS)
    writer.writeheader()
    for item in items:
        writer.writerow(item.to_dict())
    return buffer.getvalue()


def export_json(items: list[FlashcardDeck]) -> str:
    """Render FlashcardDeck records as formatted JSON text."""
    return json.dumps([item.to_dict() for item in items], indent=2)


def export_markdown(items: list[FlashcardDeck]) -> str:
    """Render FlashcardDeck records as a GitHub-flavored Markdown table."""
    lines = [
        "# Flashcard Decks Export",
        "",
        f"Total records: {len(items)}",
        "",
        "| ID | Name | Category | Status | Cards Mastered | Target | Progress |",
        "|---:|---|---|---|---:|---:|---:|",
    ]
    for item in items:
        lines.append(
            f"| {item.id} | {item.name} | {item.category} | {item.status} | "
            f"{item.cards_mastered} | {item.cards_total} | {item.progress_percent()}% |"
        )
    return "\n".join(lines) + "\n"
