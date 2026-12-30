"""Analytics and exporter tests for Stations."""
from __future__ import annotations

from app.analytics.metrics.stations import TransitStationAnalytics
from app.domain.models.stations import TransitStation
from app.infrastructure.exporters.stations import export_csv, export_json, export_markdown


def test_stations_analytics_summary_and_buckets() -> None:
    items = [
        TransitStation(id=1, **{'name': 'Stations Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Stations.'}),
        TransitStation(id=2, **{'name': 'Stations Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Stations.'}),
    ]
    summary = TransitStationAnalytics.summarize(items)
    assert summary["module"] == "stations"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 50
    assert isinstance(summary["status_breakdown"], dict)
    top = TransitStationAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TransitStationAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TransitStationAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_stations_exporters() -> None:
    items = [TransitStation(id=1, **{'name': 'Stations Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Stations.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Stations Record Alpha' in json_text
    assert "# Stations Export" in md_text
