"""Analytics and exporter tests for Suppliers."""
from __future__ import annotations

from app.analytics.metrics.suppliers import SupplyVendorAnalytics
from app.domain.models.suppliers import SupplyVendor
from app.infrastructure.exporters.suppliers import export_csv, export_json, export_markdown


def test_suppliers_analytics_summary_and_buckets() -> None:
    items = [
        SupplyVendor(id=1, **{'name': 'Suppliers Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Suppliers.'}),
        SupplyVendor(id=2, **{'name': 'Suppliers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Suppliers.'}),
    ]
    summary = SupplyVendorAnalytics.summarize(items)
    assert summary["module"] == "suppliers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 68
    assert isinstance(summary["status_breakdown"], dict)
    top = SupplyVendorAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SupplyVendorAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SupplyVendorAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_suppliers_exporters() -> None:
    items = [SupplyVendor(id=1, **{'name': 'Suppliers Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Suppliers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Suppliers Record Alpha' in json_text
    assert "# Suppliers Export" in md_text
