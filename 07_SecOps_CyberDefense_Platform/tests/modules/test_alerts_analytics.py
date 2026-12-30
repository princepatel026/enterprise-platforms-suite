"""Analytics and exporter tests for SOC Alerts."""
from __future__ import annotations

from app.analytics.metrics.alerts import SecurityAlertAnalytics
from app.domain.models.alerts import SecurityAlert
from app.infrastructure.exporters.alerts import export_csv, export_json, export_markdown


def test_alerts_analytics_summary_and_buckets() -> None:
    items = [
        SecurityAlert(id=1, **{'name': 'SOC Alerts Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for SOC Alerts.'}),
        SecurityAlert(id=2, **{'name': 'SOC Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for SOC Alerts.'}),
    ]
    summary = SecurityAlertAnalytics.summarize(items)
    assert summary["module"] == "alerts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 20
    assert isinstance(summary["status_breakdown"], dict)
    top = SecurityAlertAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SecurityAlertAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SecurityAlertAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_alerts_exporters() -> None:
    items = [SecurityAlert(id=1, **{'name': 'SOC Alerts Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for SOC Alerts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'SOC Alerts Record Alpha' in json_text
    assert "# SOC Alerts Export" in md_text
