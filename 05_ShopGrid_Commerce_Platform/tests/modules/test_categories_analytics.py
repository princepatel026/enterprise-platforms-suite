"""Analytics and exporter tests for Categories."""
from __future__ import annotations

from app.analytics.metrics.categories import CatalogCategoryAnalytics
from app.domain.models.categories import CatalogCategory
from app.infrastructure.exporters.categories import export_csv, export_json, export_markdown


def test_categories_analytics_summary_and_buckets() -> None:
    items = [
        CatalogCategory(id=1, **{'name': 'Categories Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Categories.'}),
        CatalogCategory(id=2, **{'name': 'Categories Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Categories.'}),
    ]
    summary = CatalogCategoryAnalytics.summarize(items)
    assert summary["module"] == "categories"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 26
    assert isinstance(summary["status_breakdown"], dict)
    top = CatalogCategoryAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CatalogCategoryAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CatalogCategoryAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_categories_exporters() -> None:
    items = [CatalogCategory(id=1, **{'name': 'Categories Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Categories.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Categories Record Alpha' in json_text
    assert "# Categories Export" in md_text
