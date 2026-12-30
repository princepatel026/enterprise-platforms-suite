"""Analytics and exporter tests for Shipments."""
from __future__ import annotations

from app.analytics.metrics.shipments import FreightShipmentAnalytics
from app.domain.models.shipments import FreightShipment
from app.infrastructure.exporters.shipments import export_csv, export_json, export_markdown


def test_shipments_analytics_summary_and_buckets() -> None:
    items = [
        FreightShipment(id=1, **{'name': 'Shipments Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Shipments.'}),
        FreightShipment(id=2, **{'name': 'Shipments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Shipments.'}),
    ]
    summary = FreightShipmentAnalytics.summarize(items)
    assert summary["module"] == "shipments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 20
    assert isinstance(summary["status_breakdown"], dict)
    top = FreightShipmentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FreightShipmentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FreightShipmentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_shipments_exporters() -> None:
    items = [FreightShipment(id=1, **{'name': 'Shipments Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Shipments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Shipments Record Alpha' in json_text
    assert "# Shipments Export" in md_text
