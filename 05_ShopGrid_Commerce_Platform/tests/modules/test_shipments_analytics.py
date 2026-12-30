"""Analytics and exporter tests for Shipments."""
from __future__ import annotations

from app.analytics.metrics.shipments import ShipmentOrderAnalytics
from app.domain.models.shipments import ShipmentOrder
from app.infrastructure.exporters.shipments import export_csv, export_json, export_markdown


def test_shipments_analytics_summary_and_buckets() -> None:
    items = [
        ShipmentOrder(id=1, **{'name': 'Shipments Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Shipments.'}),
        ShipmentOrder(id=2, **{'name': 'Shipments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Shipments.'}),
    ]
    summary = ShipmentOrderAnalytics.summarize(items)
    assert summary["module"] == "shipments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 89
    assert isinstance(summary["status_breakdown"], dict)
    top = ShipmentOrderAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ShipmentOrderAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ShipmentOrderAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_shipments_exporters() -> None:
    items = [ShipmentOrder(id=1, **{'name': 'Shipments Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Shipments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Shipments Record Alpha' in json_text
    assert "# Shipments Export" in md_text
