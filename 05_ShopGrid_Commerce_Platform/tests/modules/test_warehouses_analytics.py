"""Analytics and exporter tests for Warehouses."""
from __future__ import annotations

from app.analytics.metrics.warehouses import WarehouseAnalytics
from app.domain.models.warehouses import Warehouse
from app.infrastructure.exporters.warehouses import export_csv, export_json, export_markdown


def test_warehouses_analytics_summary_and_buckets() -> None:
    items = [
        Warehouse(id=1, **{'name': 'Warehouses Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Warehouses.'}),
        Warehouse(id=2, **{'name': 'Warehouses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Warehouses.'}),
    ]
    summary = WarehouseAnalytics.summarize(items)
    assert summary["module"] == "warehouses"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 80
    assert isinstance(summary["status_breakdown"], dict)
    top = WarehouseAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WarehouseAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WarehouseAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_warehouses_exporters() -> None:
    items = [Warehouse(id=1, **{'name': 'Warehouses Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Warehouses.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Warehouses Record Alpha' in json_text
    assert "# Warehouses Export" in md_text
