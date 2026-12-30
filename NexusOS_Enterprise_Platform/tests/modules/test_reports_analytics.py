"""Analytics and exporter tests for Reports Engine."""
from __future__ import annotations

from app.analytics.metrics.reports import ReportSpecAnalytics
from app.domain.models.reports import ReportSpec
from app.infrastructure.exporters.reports import export_csv, export_json, export_markdown


def test_reports_analytics_summary_and_buckets() -> None:
    items = [
        ReportSpec(id=1, **{'name': 'Weekly Productivity Summary', 'category': 'executive', 'status': 'generated', 'rows_generated': 340, 'run_count': 12, 'schedule_days': 7, 'priority': 1, 'notes': 'Cross-module KPI'}),
        ReportSpec(id=2, **{'name': 'Monthly Burn Report', 'category': 'finance', 'status': 'scheduled', 'rows_generated': 85, 'run_count': 4, 'schedule_days': 30, 'priority': 2, 'notes': 'Expenses + Subscriptions'}),
    ]
    summary = ReportSpecAnalytics.summarize(items)
    assert summary["module"] == "reports"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 425
    assert isinstance(summary["status_breakdown"], dict)
    top = ReportSpecAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ReportSpecAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ReportSpecAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_reports_exporters() -> None:
    items = [ReportSpec(id=1, **{'name': 'Weekly Productivity Summary', 'category': 'executive', 'status': 'generated', 'rows_generated': 340, 'run_count': 12, 'schedule_days': 7, 'priority': 1, 'notes': 'Cross-module KPI'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Weekly Productivity Summary' in json_text
    assert "# Reports Engine Export" in md_text
