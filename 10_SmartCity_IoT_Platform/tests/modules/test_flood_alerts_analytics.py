"""Analytics and exporter tests for Flood Alerts."""
from __future__ import annotations

from app.analytics.metrics.flood_alerts import FloodSensorAnalytics
from app.domain.models.flood_alerts import FloodSensor
from app.infrastructure.exporters.flood_alerts import export_csv, export_json, export_markdown


def test_flood_alerts_analytics_summary_and_buckets() -> None:
    items = [
        FloodSensor(id=1, **{'name': 'Flood Alerts Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Flood Alerts.'}),
        FloodSensor(id=2, **{'name': 'Flood Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Flood Alerts.'}),
    ]
    summary = FloodSensorAnalytics.summarize(items)
    assert summary["module"] == "flood_alerts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 119
    assert isinstance(summary["status_breakdown"], dict)
    top = FloodSensorAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FloodSensorAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FloodSensorAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_flood_alerts_exporters() -> None:
    items = [FloodSensor(id=1, **{'name': 'Flood Alerts Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Flood Alerts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Flood Alerts Record Alpha' in json_text
    assert "# Flood Alerts Export" in md_text
