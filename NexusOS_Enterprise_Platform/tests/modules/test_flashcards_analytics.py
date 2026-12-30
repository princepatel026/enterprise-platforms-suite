"""Analytics and exporter tests for Flashcard Decks."""
from __future__ import annotations

from app.analytics.metrics.flashcards import FlashcardDeckAnalytics
from app.domain.models.flashcards import FlashcardDeck
from app.infrastructure.exporters.flashcards import export_csv, export_json, export_markdown


def test_flashcards_analytics_summary_and_buckets() -> None:
    items = [
        FlashcardDeck(id=1, **{'name': 'Python Internals Deck', 'category': 'python', 'status': 'studying', 'cards_mastered': 34, 'reviews_done': 120, 'cards_total': 50, 'priority': 2, 'notes': 'GIL, asyncio, typing'}),
        FlashcardDeck(id=2, **{'name': 'HTTP Status Codes', 'category': 'web', 'status': 'mastered', 'cards_mastered': 25, 'reviews_done': 60, 'cards_total': 25, 'priority': 3, 'notes': 'Quick recall'}),
    ]
    summary = FlashcardDeckAnalytics.summarize(items)
    assert summary["module"] == "flashcards"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 59
    assert isinstance(summary["status_breakdown"], dict)
    top = FlashcardDeckAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FlashcardDeckAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FlashcardDeckAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_flashcards_exporters() -> None:
    items = [FlashcardDeck(id=1, **{'name': 'Python Internals Deck', 'category': 'python', 'status': 'studying', 'cards_mastered': 34, 'reviews_done': 120, 'cards_total': 50, 'priority': 2, 'notes': 'GIL, asyncio, typing'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Python Internals Deck' in json_text
    assert "# Flashcard Decks Export" in md_text
