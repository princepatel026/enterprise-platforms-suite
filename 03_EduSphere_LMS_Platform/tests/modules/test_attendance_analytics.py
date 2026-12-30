"""Analytics and exporter tests for Attendance."""
from __future__ import annotations

from app.analytics.metrics.attendance import AttendanceLogAnalytics
from app.domain.models.attendance import AttendanceLog
from app.infrastructure.exporters.attendance import export_csv, export_json, export_markdown


def test_attendance_analytics_summary_and_buckets() -> None:
    items = [
        AttendanceLog(id=1, **{'name': 'Attendance Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Attendance.'}),
        AttendanceLog(id=2, **{'name': 'Attendance Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Attendance.'}),
    ]
    summary = AttendanceLogAnalytics.summarize(items)
    assert summary["module"] == "attendance"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 47
    assert isinstance(summary["status_breakdown"], dict)
    top = AttendanceLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AttendanceLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AttendanceLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_attendance_exporters() -> None:
    items = [AttendanceLog(id=1, **{'name': 'Attendance Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Attendance.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Attendance Record Alpha' in json_text
    assert "# Attendance Export" in md_text
