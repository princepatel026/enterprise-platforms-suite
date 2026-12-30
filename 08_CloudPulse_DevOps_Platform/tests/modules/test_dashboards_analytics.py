"""Analytics and exporter tests for Dashboards."""
from __future__ import annotations

from app.analytics.metrics.dashboards import MetricBoardAnalytics
from app.domain.models.dashboards import MetricBoard
from app.infrastructure.exporters.dashboards import export_csv, export_json, export_markdown


def test_dashboards_analytics_summary_and_buckets() -> None:
    items = [
        MetricBoard(id=1, **{'name': 'Dashboards Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Dashboards.'}),
        MetricBoard(id=2, **{'name': 'Dashboards Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Dashboards.'}),
    ]
    summary = MetricBoardAnalytics.summarize(items)
    assert summary["module"] == "dashboards"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 98
    assert isinstance(summary["status_breakdown"], dict)
    top = MetricBoardAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = MetricBoardAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = MetricBoardAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_dashboards_exporters() -> None:
    items = [MetricBoard(id=1, **{'name': 'Dashboards Record Alpha', 'category': 'observability', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Dashboards.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Dashboards Record Alpha' in json_text
    assert "# Dashboards Export" in md_text
