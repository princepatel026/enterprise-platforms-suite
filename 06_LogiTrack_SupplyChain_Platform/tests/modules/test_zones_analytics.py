"""Analytics and exporter tests for Zones."""
from __future__ import annotations

from app.analytics.metrics.zones import DeliveryZoneAnalytics
from app.domain.models.zones import DeliveryZone
from app.infrastructure.exporters.zones import export_csv, export_json, export_markdown


def test_zones_analytics_summary_and_buckets() -> None:
    items = [
        DeliveryZone(id=1, **{'name': 'Zones Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Zones.'}),
        DeliveryZone(id=2, **{'name': 'Zones Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Zones.'}),
    ]
    summary = DeliveryZoneAnalytics.summarize(items)
    assert summary["module"] == "zones"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 122
    assert isinstance(summary["status_breakdown"], dict)
    top = DeliveryZoneAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DeliveryZoneAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DeliveryZoneAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_zones_exporters() -> None:
    items = [DeliveryZone(id=1, **{'name': 'Zones Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Zones.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Zones Record Alpha' in json_text
    assert "# Zones Export" in md_text
