"""Analytics and exporter tests for Collaterals."""
from __future__ import annotations

from app.analytics.metrics.collaterals import CollateralAssetAnalytics
from app.domain.models.collaterals import CollateralAsset
from app.infrastructure.exporters.collaterals import export_csv, export_json, export_markdown


def test_collaterals_analytics_summary_and_buckets() -> None:
    items = [
        CollateralAsset(id=1, **{'name': 'Collaterals Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Collaterals.'}),
        CollateralAsset(id=2, **{'name': 'Collaterals Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Collaterals.'}),
    ]
    summary = CollateralAssetAnalytics.summarize(items)
    assert summary["module"] == "collaterals"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 53
    assert isinstance(summary["status_breakdown"], dict)
    top = CollateralAssetAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CollateralAssetAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CollateralAssetAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_collaterals_exporters() -> None:
    items = [CollateralAsset(id=1, **{'name': 'Collaterals Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Collaterals.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Collaterals Record Alpha' in json_text
    assert "# Collaterals Export" in md_text
