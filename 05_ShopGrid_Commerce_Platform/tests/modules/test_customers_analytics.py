"""Analytics and exporter tests for Customers."""
from __future__ import annotations

from app.analytics.metrics.customers import ShopperProfileAnalytics
from app.domain.models.customers import ShopperProfile
from app.infrastructure.exporters.customers import export_csv, export_json, export_markdown


def test_customers_analytics_summary_and_buckets() -> None:
    items = [
        ShopperProfile(id=1, **{'name': 'Customers Record Alpha', 'category': 'crm', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Customers.'}),
        ShopperProfile(id=2, **{'name': 'Customers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Customers.'}),
    ]
    summary = ShopperProfileAnalytics.summarize(items)
    assert summary["module"] == "customers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 38
    assert isinstance(summary["status_breakdown"], dict)
    top = ShopperProfileAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ShopperProfileAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ShopperProfileAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_customers_exporters() -> None:
    items = [ShopperProfile(id=1, **{'name': 'Customers Record Alpha', 'category': 'crm', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Customers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Customers Record Alpha' in json_text
    assert "# Customers Export" in md_text
