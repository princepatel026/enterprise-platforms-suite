"""Analytics and exporter tests for Bookmark Vault."""
from __future__ import annotations

from app.analytics.metrics.bookmarks import BookmarkAnalytics
from app.domain.models.bookmarks import Bookmark
from app.infrastructure.exporters.bookmarks import export_csv, export_json, export_markdown


def test_bookmarks_analytics_summary_and_buckets() -> None:
    items = [
        Bookmark(id=1, **{'name': 'FastAPI Documentation', 'category': 'engineering', 'status': 'favorite', 'click_count': 42, 'quality_rating': 5, 'review_days': 30, 'priority': 1, 'notes': 'https://fastapi.tiangolo.com'}),
        Bookmark(id=2, **{'name': 'SQLite WAL Guide', 'category': 'database', 'status': 'verified', 'click_count': 12, 'quality_rating': 4, 'review_days': 60, 'priority': 3, 'notes': 'https://sqlite.org/wal.html'}),
    ]
    summary = BookmarkAnalytics.summarize(items)
    assert summary["module"] == "bookmarks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 54
    assert isinstance(summary["status_breakdown"], dict)
    top = BookmarkAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BookmarkAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BookmarkAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_bookmarks_exporters() -> None:
    items = [Bookmark(id=1, **{'name': 'FastAPI Documentation', 'category': 'engineering', 'status': 'favorite', 'click_count': 42, 'quality_rating': 5, 'review_days': 30, 'priority': 1, 'notes': 'https://fastapi.tiangolo.com'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'FastAPI Documentation' in json_text
    assert "# Bookmark Vault Export" in md_text
