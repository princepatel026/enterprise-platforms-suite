"""Analytics and exporter tests for Overtime Logs."""
from __future__ import annotations

from app.analytics.metrics.overtime import OvertimeLogAnalytics
from app.domain.models.overtime import OvertimeLog
from app.infrastructure.exporters.overtime import export_csv, export_json, export_markdown


def test_overtime_analytics_summary_and_buckets() -> None:
    items = [
        OvertimeLog(id=1, **{'name': 'Overtime Logs Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Overtime Logs.'}),
        OvertimeLog(id=2, **{'name': 'Overtime Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Overtime Logs.'}),
    ]
    summary = OvertimeLogAnalytics.summarize(items)
    assert summary["module"] == "overtime"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 68
    assert isinstance(summary["status_breakdown"], dict)
    top = OvertimeLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OvertimeLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OvertimeLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_overtime_exporters() -> None:
    items = [OvertimeLog(id=1, **{'name': 'Overtime Logs Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Overtime Logs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Overtime Logs Record Alpha' in json_text
    assert "# Overtime Logs Export" in md_text
