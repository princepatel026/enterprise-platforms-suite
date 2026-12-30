"""Analytics and exporter tests for Products."""
from __future__ import annotations

from app.analytics.metrics.products import ProductAnalytics
from app.domain.models.products import Product
from app.infrastructure.exporters.products import export_csv, export_json, export_markdown


def test_products_analytics_summary_and_buckets() -> None:
    items = [
        Product(id=1, **{'name': 'Products Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Products.'}),
        Product(id=2, **{'name': 'Products Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Products.'}),
    ]
    summary = ProductAnalytics.summarize(items)
    assert summary["module"] == "products"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 20
    assert isinstance(summary["status_breakdown"], dict)
    top = ProductAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ProductAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ProductAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_products_exporters() -> None:
    items = [Product(id=1, **{'name': 'Products Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Products.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Products Record Alpha' in json_text
    assert "# Products Export" in md_text
