"""Analytics and exporter tests for Fleet Vehicles."""
from __future__ import annotations

from app.analytics.metrics.vehicles import FleetVehicleAnalytics
from app.domain.models.vehicles import FleetVehicle
from app.infrastructure.exporters.vehicles import export_csv, export_json, export_markdown


def test_vehicles_analytics_summary_and_buckets() -> None:
    items = [
        FleetVehicle(id=1, **{'name': 'Fleet Vehicles Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Fleet Vehicles.'}),
        FleetVehicle(id=2, **{'name': 'Fleet Vehicles Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Fleet Vehicles.'}),
    ]
    summary = FleetVehicleAnalytics.summarize(items)
    assert summary["module"] == "vehicles"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 35
    assert isinstance(summary["status_breakdown"], dict)
    top = FleetVehicleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FleetVehicleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FleetVehicleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_vehicles_exporters() -> None:
    items = [FleetVehicle(id=1, **{'name': 'Fleet Vehicles Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Fleet Vehicles.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Fleet Vehicles Record Alpha' in json_text
    assert "# Fleet Vehicles Export" in md_text
