"""Analytics and exporter tests for Announcements."""
from __future__ import annotations

from app.analytics.metrics.announcements import HrNoticeAnalytics
from app.domain.models.announcements import HrNotice
from app.infrastructure.exporters.announcements import export_csv, export_json, export_markdown


def test_announcements_analytics_summary_and_buckets() -> None:
    items = [
        HrNotice(id=1, **{'name': 'Announcements Record Alpha', 'category': 'culture', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Announcements.'}),
        HrNotice(id=2, **{'name': 'Announcements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Announcements.'}),
    ]
    summary = HrNoticeAnalytics.summarize(items)
    assert summary["module"] == "announcements"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 113
    assert isinstance(summary["status_breakdown"], dict)
    top = HrNoticeAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HrNoticeAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HrNoticeAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_announcements_exporters() -> None:
    items = [HrNotice(id=1, **{'name': 'Announcements Record Alpha', 'category': 'culture', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Announcements.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Announcements Record Alpha' in json_text
    assert "# Announcements Export" in md_text
