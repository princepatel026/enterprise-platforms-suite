"""Analytics and exporter tests for Bundles."""
from __future__ import annotations

from app.analytics.metrics.bundles import ProductBundleAnalytics
from app.domain.models.bundles import ProductBundle
from app.infrastructure.exporters.bundles import export_csv, export_json, export_markdown


def test_bundles_analytics_summary_and_buckets() -> None:
    items = [
        ProductBundle(id=1, **{'name': 'Bundles Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Bundles.'}),
        ProductBundle(id=2, **{'name': 'Bundles Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Bundles.'}),
    ]
    summary = ProductBundleAnalytics.summarize(items)
    assert summary["module"] == "bundles"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 101
    assert isinstance(summary["status_breakdown"], dict)
    top = ProductBundleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ProductBundleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ProductBundleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_bundles_exporters() -> None:
    items = [ProductBundle(id=1, **{'name': 'Bundles Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Bundles.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Bundles Record Alpha' in json_text
    assert "# Bundles Export" in md_text
