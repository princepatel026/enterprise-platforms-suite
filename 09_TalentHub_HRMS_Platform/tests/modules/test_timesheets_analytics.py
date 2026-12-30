"""Analytics and exporter tests for Timesheets."""
from __future__ import annotations

from app.analytics.metrics.timesheets import TimesheetLogAnalytics
from app.domain.models.timesheets import TimesheetLog
from app.infrastructure.exporters.timesheets import export_csv, export_json, export_markdown


def test_timesheets_analytics_summary_and_buckets() -> None:
    items = [
        TimesheetLog(id=1, **{'name': 'Timesheets Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Timesheets.'}),
        TimesheetLog(id=2, **{'name': 'Timesheets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Timesheets.'}),
    ]
    summary = TimesheetLogAnalytics.summarize(items)
    assert summary["module"] == "timesheets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 56
    assert isinstance(summary["status_breakdown"], dict)
    top = TimesheetLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TimesheetLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TimesheetLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_timesheets_exporters() -> None:
    items = [TimesheetLog(id=1, **{'name': 'Timesheets Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Timesheets.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Timesheets Record Alpha' in json_text
    assert "# Timesheets Export" in md_text
