"""Analytics and exporter tests for Code Snippet Vault."""
from __future__ import annotations

from app.analytics.metrics.snippets import CodeSnippetAnalytics
from app.domain.models.snippets import CodeSnippet
from app.infrastructure.exporters.snippets import export_csv, export_json, export_markdown


def test_snippets_analytics_summary_and_buckets() -> None:
    items = [
        CodeSnippet(id=1, **{'name': 'SQLite WAL Connection', 'category': 'python', 'status': 'favorite', 'use_count': 31, 'stars': 5, 'line_count': 12, 'priority': 1, 'notes': 'PRAGMA journal_mode=WAL;'}),
        CodeSnippet(id=2, **{'name': 'Pytest Fixture Factory', 'category': 'testing', 'status': 'verified', 'use_count': 18, 'stars': 4, 'line_count': 18, 'priority': 2, 'notes': 'Reusable tmp_path DB'}),
    ]
    summary = CodeSnippetAnalytics.summarize(items)
    assert summary["module"] == "snippets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 49
    assert isinstance(summary["status_breakdown"], dict)
    top = CodeSnippetAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CodeSnippetAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CodeSnippetAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_snippets_exporters() -> None:
    items = [CodeSnippet(id=1, **{'name': 'SQLite WAL Connection', 'category': 'python', 'status': 'favorite', 'use_count': 31, 'stars': 5, 'line_count': 12, 'priority': 1, 'notes': 'PRAGMA journal_mode=WAL;'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'SQLite WAL Connection' in json_text
    assert "# Code Snippet Vault Export" in md_text
