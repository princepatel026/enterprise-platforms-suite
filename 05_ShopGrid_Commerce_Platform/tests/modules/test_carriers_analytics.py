"""Analytics and exporter tests for Carriers."""
from __future__ import annotations

from app.analytics.metrics.carriers import ShippingCarrierAnalytics
from app.domain.models.carriers import ShippingCarrier
from app.infrastructure.exporters.carriers import export_csv, export_json, export_markdown


def test_carriers_analytics_summary_and_buckets() -> None:
    items = [
        ShippingCarrier(id=1, **{'name': 'Carriers Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Carriers.'}),
        ShippingCarrier(id=2, **{'name': 'Carriers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Carriers.'}),
    ]
    summary = ShippingCarrierAnalytics.summarize(items)
    assert summary["module"] == "carriers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 92
    assert isinstance(summary["status_breakdown"], dict)
    top = ShippingCarrierAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ShippingCarrierAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ShippingCarrierAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_carriers_exporters() -> None:
    items = [ShippingCarrier(id=1, **{'name': 'Carriers Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Carriers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Carriers Record Alpha' in json_text
    assert "# Carriers Export" in md_text
