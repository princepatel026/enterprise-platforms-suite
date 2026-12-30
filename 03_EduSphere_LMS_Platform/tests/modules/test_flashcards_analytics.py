"""Analytics and exporter tests for Study Decks."""
from __future__ import annotations

from app.analytics.metrics.flashcards import StudyDeckAnalytics
from app.domain.models.flashcards import StudyDeck
from app.infrastructure.exporters.flashcards import export_csv, export_json, export_markdown


def test_flashcards_analytics_summary_and_buckets() -> None:
    items = [
        StudyDeck(id=1, **{'name': 'Study Decks Record Alpha', 'category': 'learning', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Study Decks.'}),
        StudyDeck(id=2, **{'name': 'Study Decks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Study Decks.'}),
    ]
    summary = StudyDeckAnalytics.summarize(items)
    assert summary["module"] == "flashcards"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 107
    assert isinstance(summary["status_breakdown"], dict)
    top = StudyDeckAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = StudyDeckAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = StudyDeckAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_flashcards_exporters() -> None:
    items = [StudyDeck(id=1, **{'name': 'Study Decks Record Alpha', 'category': 'learning', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Study Decks.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Study Decks Record Alpha' in json_text
    assert "# Study Decks Export" in md_text
