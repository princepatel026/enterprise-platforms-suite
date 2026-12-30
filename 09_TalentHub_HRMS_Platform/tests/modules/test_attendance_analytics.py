"""Analytics and exporter tests for Attendance."""
from __future__ import annotations

from app.analytics.metrics.attendance import WorkAttendanceAnalytics
from app.domain.models.attendance import WorkAttendance
from app.infrastructure.exporters.attendance import export_csv, export_json, export_markdown


def test_attendance_analytics_summary_and_buckets() -> None:
    items = [
        WorkAttendance(id=1, **{'name': 'Attendance Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Attendance.'}),
        WorkAttendance(id=2, **{'name': 'Attendance Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Attendance.'}),
    ]
    summary = WorkAttendanceAnalytics.summarize(items)
    assert summary["module"] == "attendance"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 53
    assert isinstance(summary["status_breakdown"], dict)
    top = WorkAttendanceAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WorkAttendanceAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WorkAttendanceAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_attendance_exporters() -> None:
    items = [WorkAttendance(id=1, **{'name': 'Attendance Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Attendance.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Attendance Record Alpha' in json_text
    assert "# Attendance Export" in md_text
