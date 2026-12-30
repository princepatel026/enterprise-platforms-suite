"""Analytics and exporter tests for Announcements."""
from __future__ import annotations

from app.analytics.metrics.announcements import AnnouncementAnalytics
from app.domain.models.announcements import Announcement
from app.infrastructure.exporters.announcements import export_csv, export_json, export_markdown


def test_announcements_analytics_summary_and_buckets() -> None:
    items = [
        Announcement(id=1, **{'name': 'Announcements Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Announcements.'}),
        Announcement(id=2, **{'name': 'Announcements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Announcements.'}),
    ]
    summary = AnnouncementAnalytics.summarize(items)
    assert summary["module"] == "announcements"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 122
    assert isinstance(summary["status_breakdown"], dict)
    top = AnnouncementAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AnnouncementAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AnnouncementAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_announcements_exporters() -> None:
    items = [Announcement(id=1, **{'name': 'Announcements Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Announcements.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Announcements Record Alpha' in json_text
    assert "# Announcements Export" in md_text
