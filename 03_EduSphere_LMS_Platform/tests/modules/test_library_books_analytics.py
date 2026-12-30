"""Analytics and exporter tests for Library Books."""
from __future__ import annotations

from app.analytics.metrics.library_books import LibraryBookAnalytics
from app.domain.models.library_books import LibraryBook
from app.infrastructure.exporters.library_books import export_csv, export_json, export_markdown


def test_library_books_analytics_summary_and_buckets() -> None:
    items = [
        LibraryBook(id=1, **{'name': 'Library Books Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Library Books.'}),
        LibraryBook(id=2, **{'name': 'Library Books Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Library Books.'}),
    ]
    summary = LibraryBookAnalytics.summarize(items)
    assert summary["module"] == "library_books"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 59
    assert isinstance(summary["status_breakdown"], dict)
    top = LibraryBookAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LibraryBookAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LibraryBookAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_library_books_exporters() -> None:
    items = [LibraryBook(id=1, **{'name': 'Library Books Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Library Books.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Library Books Record Alpha' in json_text
    assert "# Library Books Export" in md_text
