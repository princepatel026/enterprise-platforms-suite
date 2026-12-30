"""Analytics and exporter tests for SEO Pages."""
from __future__ import annotations

from app.analytics.metrics.seo_meta import SeoMetadataAnalytics
from app.domain.models.seo_meta import SeoMetadata
from app.infrastructure.exporters.seo_meta import export_csv, export_json, export_markdown


def test_seo_meta_analytics_summary_and_buckets() -> None:
    items = [
        SeoMetadata(id=1, **{'name': 'SEO Pages Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for SEO Pages.'}),
        SeoMetadata(id=2, **{'name': 'SEO Pages Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for SEO Pages.'}),
    ]
    summary = SeoMetadataAnalytics.summarize(items)
    assert summary["module"] == "seo_meta"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 122
    assert isinstance(summary["status_breakdown"], dict)
    top = SeoMetadataAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SeoMetadataAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SeoMetadataAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_seo_meta_exporters() -> None:
    items = [SeoMetadata(id=1, **{'name': 'SEO Pages Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for SEO Pages.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'SEO Pages Record Alpha' in json_text
    assert "# SEO Pages Export" in md_text
