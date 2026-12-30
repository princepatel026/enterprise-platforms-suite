"""Analytics and exporter tests for HR Reports."""
from __future__ import annotations

from app.analytics.metrics.reports import HrReportAnalytics
from app.domain.models.reports import HrReport
from app.infrastructure.exporters.reports import export_csv, export_json, export_markdown


def test_reports_analytics_summary_and_buckets() -> None:
    items = [
        HrReport(id=1, **{'name': 'HR Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for HR Reports.'}),
        HrReport(id=2, **{'name': 'HR Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for HR Reports.'}),
    ]
    summary = HrReportAnalytics.summarize(items)
    assert summary["module"] == "reports"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 134
    assert isinstance(summary["status_breakdown"], dict)
    top = HrReportAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HrReportAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HrReportAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_reports_exporters() -> None:
    items = [HrReport(id=1, **{'name': 'HR Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for HR Reports.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'HR Reports Record Alpha' in json_text
    assert "# HR Reports Export" in md_text
