"""Analytics and exporter tests for Shift Schedules."""
from __future__ import annotations

from app.analytics.metrics.shifts import ShiftScheduleAnalytics
from app.domain.models.shifts import ShiftSchedule
from app.infrastructure.exporters.shifts import export_csv, export_json, export_markdown


def test_shifts_analytics_summary_and_buckets() -> None:
    items = [
        ShiftSchedule(id=1, **{'name': 'Shift Schedules Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Shift Schedules.'}),
        ShiftSchedule(id=2, **{'name': 'Shift Schedules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Shift Schedules.'}),
    ]
    summary = ShiftScheduleAnalytics.summarize(items)
    assert summary["module"] == "shifts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 65
    assert isinstance(summary["status_breakdown"], dict)
    top = ShiftScheduleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ShiftScheduleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ShiftScheduleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_shifts_exporters() -> None:
    items = [ShiftSchedule(id=1, **{'name': 'Shift Schedules Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Shift Schedules.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Shift Schedules Record Alpha' in json_text
    assert "# Shift Schedules Export" in md_text
