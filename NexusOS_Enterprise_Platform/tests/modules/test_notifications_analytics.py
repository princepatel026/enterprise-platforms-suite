"""Analytics and exporter tests for Notification Center."""
from __future__ import annotations

from app.analytics.metrics.notifications import NotificationAnalytics
from app.domain.models.notifications import Notification
from app.infrastructure.exporters.notifications import export_csv, export_json, export_markdown


def test_notifications_analytics_summary_and_buckets() -> None:
    items = [
        Notification(id=1, **{'name': 'Daily Backup Completed', 'category': 'system', 'status': 'unread', 'severity': 1, 'retry_count': 0, 'ttl_hours': 24, 'priority': 3, 'notes': 'SQLite snapshot ok'}),
        Notification(id=2, **{'name': 'Invoice Due Soon', 'category': 'finance', 'status': 'read', 'severity': 3, 'retry_count': 1, 'ttl_hours': 72, 'priority': 1, 'notes': 'INV-2026-001'}),
    ]
    summary = NotificationAnalytics.summarize(items)
    assert summary["module"] == "notifications"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 4
    assert isinstance(summary["status_breakdown"], dict)
    top = NotificationAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = NotificationAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = NotificationAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_notifications_exporters() -> None:
    items = [Notification(id=1, **{'name': 'Daily Backup Completed', 'category': 'system', 'status': 'unread', 'severity': 1, 'retry_count': 0, 'ttl_hours': 24, 'priority': 3, 'notes': 'SQLite snapshot ok'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Daily Backup Completed' in json_text
    assert "# Notification Center Export" in md_text
