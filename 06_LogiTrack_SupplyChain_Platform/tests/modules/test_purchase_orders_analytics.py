"""Analytics and exporter tests for Purchase Orders."""
from __future__ import annotations

from app.analytics.metrics.purchase_orders import PurchaseOrderAnalytics
from app.domain.models.purchase_orders import PurchaseOrder
from app.infrastructure.exporters.purchase_orders import export_csv, export_json, export_markdown


def test_purchase_orders_analytics_summary_and_buckets() -> None:
    items = [
        PurchaseOrder(id=1, **{'name': 'Purchase Orders Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Purchase Orders.'}),
        PurchaseOrder(id=2, **{'name': 'Purchase Orders Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Purchase Orders.'}),
    ]
    summary = PurchaseOrderAnalytics.summarize(items)
    assert summary["module"] == "purchase_orders"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 71
    assert isinstance(summary["status_breakdown"], dict)
    top = PurchaseOrderAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PurchaseOrderAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PurchaseOrderAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_purchase_orders_exporters() -> None:
    items = [PurchaseOrder(id=1, **{'name': 'Purchase Orders Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Purchase Orders.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Purchase Orders Record Alpha' in json_text
    assert "# Purchase Orders Export" in md_text
