"""Analytics and exporter tests for Laptops & Assets."""
from __future__ import annotations

from app.analytics.metrics.assets import AssignedAssetAnalytics
from app.domain.models.assets import AssignedAsset
from app.infrastructure.exporters.assets import export_csv, export_json, export_markdown


def test_assets_analytics_summary_and_buckets() -> None:
    items = [
        AssignedAsset(id=1, **{'name': 'Laptops & Assets Record Alpha', 'category': 'it', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Laptops & Assets.'}),
        AssignedAsset(id=2, **{'name': 'Laptops & Assets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Laptops & Assets.'}),
    ]
    summary = AssignedAssetAnalytics.summarize(items)
    assert summary["module"] == "assets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 122
    assert isinstance(summary["status_breakdown"], dict)
    top = AssignedAssetAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AssignedAssetAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AssignedAssetAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_assets_exporters() -> None:
    items = [AssignedAsset(id=1, **{'name': 'Laptops & Assets Record Alpha', 'category': 'it', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Laptops & Assets.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Laptops & Assets Record Alpha' in json_text
    assert "# Laptops & Assets Export" in md_text
