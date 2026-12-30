"""Analytics and exporter tests for Brands."""
from __future__ import annotations

from app.analytics.metrics.brands import BrandProfileAnalytics
from app.domain.models.brands import BrandProfile
from app.infrastructure.exporters.brands import export_csv, export_json, export_markdown


def test_brands_analytics_summary_and_buckets() -> None:
    items = [
        BrandProfile(id=1, **{'name': 'Brands Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Brands.'}),
        BrandProfile(id=2, **{'name': 'Brands Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Brands.'}),
    ]
    summary = BrandProfileAnalytics.summarize(items)
    assert summary["module"] == "brands"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 29
    assert isinstance(summary["status_breakdown"], dict)
    top = BrandProfileAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BrandProfileAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BrandProfileAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_brands_exporters() -> None:
    items = [BrandProfile(id=1, **{'name': 'Brands Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Brands.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Brands Record Alpha' in json_text
    assert "# Brands Export" in md_text
