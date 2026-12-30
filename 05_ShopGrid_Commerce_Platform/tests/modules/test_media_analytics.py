"""Analytics and exporter tests for Media Assets."""
from __future__ import annotations

from app.analytics.metrics.media import ProductMediaAnalytics
from app.domain.models.media import ProductMedia
from app.infrastructure.exporters.media import export_csv, export_json, export_markdown


def test_media_analytics_summary_and_buckets() -> None:
    items = [
        ProductMedia(id=1, **{'name': 'Media Assets Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Media Assets.'}),
        ProductMedia(id=2, **{'name': 'Media Assets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Media Assets.'}),
    ]
    summary = ProductMediaAnalytics.summarize(items)
    assert summary["module"] == "media"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 119
    assert isinstance(summary["status_breakdown"], dict)
    top = ProductMediaAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ProductMediaAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ProductMediaAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_media_exporters() -> None:
    items = [ProductMedia(id=1, **{'name': 'Media Assets Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Media Assets.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Media Assets Record Alpha' in json_text
    assert "# Media Assets Export" in md_text
