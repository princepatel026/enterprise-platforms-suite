"""Analytics and exporter tests for Reports."""
from __future__ import annotations

from app.analytics.metrics.reports import LogisticsReportAnalytics
from app.domain.models.reports import LogisticsReport
from app.infrastructure.exporters.reports import export_csv, export_json, export_markdown


def test_reports_analytics_summary_and_buckets() -> None:
    items = [
        LogisticsReport(id=1, **{'name': 'Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for Reports.'}),
        LogisticsReport(id=2, **{'name': 'Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for Reports.'}),
    ]
    summary = LogisticsReportAnalytics.summarize(items)
    assert summary["module"] == "reports"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 134
    assert isinstance(summary["status_breakdown"], dict)
    top = LogisticsReportAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LogisticsReportAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LogisticsReportAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_reports_exporters() -> None:
    items = [LogisticsReport(id=1, **{'name': 'Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for Reports.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Reports Record Alpha' in json_text
    assert "# Reports Export" in md_text
