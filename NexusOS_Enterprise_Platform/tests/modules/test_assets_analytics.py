"""Analytics and exporter tests for Asset Registry."""
from __future__ import annotations

from app.analytics.metrics.assets import DigitalAssetAnalytics
from app.domain.models.assets import DigitalAsset
from app.infrastructure.exporters.assets import export_csv, export_json, export_markdown


def test_assets_analytics_summary_and_buckets() -> None:
    items = [
        DigitalAsset(id=1, **{'name': 'Brand Kit 2026.zip', 'category': 'design', 'status': 'active', 'size_kb': 4200, 'downloads': 19, 'max_size_kb': 10240, 'priority': 2, 'notes': 'Logos and palette'}),
        DigitalAsset(id=2, **{'name': 'Architecture Diagram.svg', 'category': 'docs', 'status': 'locked', 'size_kb': 180, 'downloads': 44, 'max_size_kb': 2048, 'priority': 1, 'notes': 'v1.0 approved'}),
    ]
    summary = DigitalAssetAnalytics.summarize(items)
    assert summary["module"] == "assets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 4380
    assert isinstance(summary["status_breakdown"], dict)
    top = DigitalAssetAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DigitalAssetAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DigitalAssetAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_assets_exporters() -> None:
    items = [DigitalAsset(id=1, **{'name': 'Brand Kit 2026.zip', 'category': 'design', 'status': 'active', 'size_kb': 4200, 'downloads': 19, 'max_size_kb': 10240, 'priority': 2, 'notes': 'Logos and palette'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Brand Kit 2026.zip' in json_text
    assert "# Asset Registry Export" in md_text
