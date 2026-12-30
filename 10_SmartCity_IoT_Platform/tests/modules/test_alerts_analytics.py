"""Analytics and exporter tests for System Alerts."""
from __future__ import annotations

from app.analytics.metrics.alerts import CityAlertAnalytics
from app.domain.models.alerts import CityAlert
from app.infrastructure.exporters.alerts import export_csv, export_json, export_markdown


def test_alerts_analytics_summary_and_buckets() -> None:
    items = [
        CityAlert(id=1, **{'name': 'System Alerts Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for System Alerts.'}),
        CityAlert(id=2, **{'name': 'System Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for System Alerts.'}),
    ]
    summary = CityAlertAnalytics.summarize(items)
    assert summary["module"] == "alerts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 131
    assert isinstance(summary["status_breakdown"], dict)
    top = CityAlertAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CityAlertAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CityAlertAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_alerts_exporters() -> None:
    items = [CityAlert(id=1, **{'name': 'System Alerts Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for System Alerts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'System Alerts Record Alpha' in json_text
    assert "# System Alerts Export" in md_text
