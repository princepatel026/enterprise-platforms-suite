"""Analytics and exporter tests for Holiday Calendar."""
from __future__ import annotations

from app.analytics.metrics.holidays import HolidayEntryAnalytics
from app.domain.models.holidays import HolidayEntry
from app.infrastructure.exporters.holidays import export_csv, export_json, export_markdown


def test_holidays_analytics_summary_and_buckets() -> None:
    items = [
        HolidayEntry(id=1, **{'name': 'Holiday Calendar Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Holiday Calendar.'}),
        HolidayEntry(id=2, **{'name': 'Holiday Calendar Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Holiday Calendar.'}),
    ]
    summary = HolidayEntryAnalytics.summarize(items)
    assert summary["module"] == "holidays"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 62
    assert isinstance(summary["status_breakdown"], dict)
    top = HolidayEntryAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HolidayEntryAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HolidayEntryAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_holidays_exporters() -> None:
    items = [HolidayEntry(id=1, **{'name': 'Holiday Calendar Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Holiday Calendar.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Holiday Calendar Record Alpha' in json_text
    assert "# Holiday Calendar Export" in md_text
