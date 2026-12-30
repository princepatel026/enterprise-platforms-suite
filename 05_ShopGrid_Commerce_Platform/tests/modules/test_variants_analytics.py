"""Analytics and exporter tests for SKU Variants."""
from __future__ import annotations

from app.analytics.metrics.variants import ProductVariantAnalytics
from app.domain.models.variants import ProductVariant
from app.infrastructure.exporters.variants import export_csv, export_json, export_markdown


def test_variants_analytics_summary_and_buckets() -> None:
    items = [
        ProductVariant(id=1, **{'name': 'SKU Variants Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for SKU Variants.'}),
        ProductVariant(id=2, **{'name': 'SKU Variants Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for SKU Variants.'}),
    ]
    summary = ProductVariantAnalytics.summarize(items)
    assert summary["module"] == "variants"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 23
    assert isinstance(summary["status_breakdown"], dict)
    top = ProductVariantAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ProductVariantAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ProductVariantAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_variants_exporters() -> None:
    items = [ProductVariant(id=1, **{'name': 'SKU Variants Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for SKU Variants.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'SKU Variants Record Alpha' in json_text
    assert "# SKU Variants Export" in md_text
