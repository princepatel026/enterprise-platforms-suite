"""Analytics and exporter tests for IoT Sensors."""
from __future__ import annotations

from app.analytics.metrics.sensors import IotSensorAnalytics
from app.domain.models.sensors import IotSensor
from app.infrastructure.exporters.sensors import export_csv, export_json, export_markdown


def test_sensors_analytics_summary_and_buckets() -> None:
    items = [
        IotSensor(id=1, **{'name': 'IoT Sensors Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for IoT Sensors.'}),
        IotSensor(id=2, **{'name': 'IoT Sensors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for IoT Sensors.'}),
    ]
    summary = IotSensorAnalytics.summarize(items)
    assert summary["module"] == "sensors"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 20
    assert isinstance(summary["status_breakdown"], dict)
    top = IotSensorAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = IotSensorAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = IotSensorAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_sensors_exporters() -> None:
    items = [IotSensor(id=1, **{'name': 'IoT Sensors Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for IoT Sensors.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'IoT Sensors Record Alpha' in json_text
    assert "# IoT Sensors Export" in md_text
