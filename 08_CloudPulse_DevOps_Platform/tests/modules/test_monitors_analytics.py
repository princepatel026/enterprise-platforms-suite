"""Analytics and exporter tests for Health Checks."""
from __future__ import annotations

from app.analytics.metrics.monitors import HealthMonitorAnalytics
from app.domain.models.monitors import HealthMonitor
from app.infrastructure.exporters.monitors import export_csv, export_json, export_markdown


def test_monitors_analytics_summary_and_buckets() -> None:
    items = [
        HealthMonitor(id=1, **{'name': 'Health Checks Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Health Checks.'}),
        HealthMonitor(id=2, **{'name': 'Health Checks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Health Checks.'}),
    ]
    summary = HealthMonitorAnalytics.summarize(items)
    assert summary["module"] == "monitors"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 77
    assert isinstance(summary["status_breakdown"], dict)
    top = HealthMonitorAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HealthMonitorAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HealthMonitorAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_monitors_exporters() -> None:
    items = [HealthMonitor(id=1, **{'name': 'Health Checks Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Health Checks.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Health Checks Record Alpha' in json_text
    assert "# Health Checks Export" in md_text
