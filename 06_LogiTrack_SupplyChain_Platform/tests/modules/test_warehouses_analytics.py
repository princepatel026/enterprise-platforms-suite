"""Analytics and exporter tests for Warehouses."""
from __future__ import annotations

from app.analytics.metrics.warehouses import HubWarehouseAnalytics
from app.domain.models.warehouses import HubWarehouse
from app.infrastructure.exporters.warehouses import export_csv, export_json, export_markdown


def test_warehouses_analytics_summary_and_buckets() -> None:
    items = [
        HubWarehouse(id=1, **{'name': 'Warehouses Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Warehouses.'}),
        HubWarehouse(id=2, **{'name': 'Warehouses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Warehouses.'}),
    ]
    summary = HubWarehouseAnalytics.summarize(items)
    assert summary["module"] == "warehouses"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 29
    assert isinstance(summary["status_breakdown"], dict)
    top = HubWarehouseAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HubWarehouseAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HubWarehouseAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_warehouses_exporters() -> None:
    items = [HubWarehouse(id=1, **{'name': 'Warehouses Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Warehouses.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Warehouses Record Alpha' in json_text
    assert "# Warehouses Export" in md_text
