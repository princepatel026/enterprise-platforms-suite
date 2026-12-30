"""Analytics and exporter tests for Smart Parking."""
from __future__ import annotations

from app.analytics.metrics.parking import ParkingLotAnalytics
from app.domain.models.parking import ParkingLot
from app.infrastructure.exporters.parking import export_csv, export_json, export_markdown


def test_parking_analytics_summary_and_buckets() -> None:
    items = [
        ParkingLot(id=1, **{'name': 'Smart Parking Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Smart Parking.'}),
        ParkingLot(id=2, **{'name': 'Smart Parking Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Smart Parking.'}),
    ]
    summary = ParkingLotAnalytics.summarize(items)
    assert summary["module"] == "parking"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 38
    assert isinstance(summary["status_breakdown"], dict)
    top = ParkingLotAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ParkingLotAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ParkingLotAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_parking_exporters() -> None:
    items = [ParkingLot(id=1, **{'name': 'Smart Parking Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Smart Parking.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Smart Parking Record Alpha' in json_text
    assert "# Smart Parking Export" in md_text
