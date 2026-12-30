"""Analytics and exporter tests for Inventory Registry."""
from __future__ import annotations

from app.analytics.metrics.inventory import InventoryItemAnalytics
from app.domain.models.inventory import InventoryItem
from app.infrastructure.exporters.inventory import export_csv, export_json, export_markdown


def test_inventory_analytics_summary_and_buckets() -> None:
    items = [
        InventoryItem(id=1, **{'name': 'USB-C Docking Station', 'category': 'hardware', 'status': 'in_stock', 'quantity': 24, 'unit_cost_cents': 7900, 'reorder_level': 5, 'priority': 2, 'notes': 'Warehouse A'}),
        InventoryItem(id=2, **{'name': 'Thermal Labels Pack', 'category': 'supplies', 'status': 'low_stock', 'quantity': 3, 'unit_cost_cents': 1200, 'reorder_level': 10, 'priority': 1, 'notes': 'Reorder this week'}),
    ]
    summary = InventoryItemAnalytics.summarize(items)
    assert summary["module"] == "inventory"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 27
    assert isinstance(summary["status_breakdown"], dict)
    top = InventoryItemAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = InventoryItemAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = InventoryItemAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_inventory_exporters() -> None:
    items = [InventoryItem(id=1, **{'name': 'USB-C Docking Station', 'category': 'hardware', 'status': 'in_stock', 'quantity': 24, 'unit_cost_cents': 7900, 'reorder_level': 5, 'priority': 2, 'notes': 'Warehouse A'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'USB-C Docking Station' in json_text
    assert "# Inventory Registry Export" in md_text
