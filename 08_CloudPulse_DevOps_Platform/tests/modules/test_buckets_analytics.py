"""Analytics and exporter tests for Storage Buckets."""
from __future__ import annotations

from app.analytics.metrics.buckets import ObjectBucketAnalytics
from app.domain.models.buckets import ObjectBucket
from app.infrastructure.exporters.buckets import export_csv, export_json, export_markdown


def test_buckets_analytics_summary_and_buckets() -> None:
    items = [
        ObjectBucket(id=1, **{'name': 'Storage Buckets Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Storage Buckets.'}),
        ObjectBucket(id=2, **{'name': 'Storage Buckets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Storage Buckets.'}),
    ]
    summary = ObjectBucketAnalytics.summarize(items)
    assert summary["module"] == "buckets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 71
    assert isinstance(summary["status_breakdown"], dict)
    top = ObjectBucketAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ObjectBucketAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ObjectBucketAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_buckets_exporters() -> None:
    items = [ObjectBucket(id=1, **{'name': 'Storage Buckets Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Storage Buckets.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Storage Buckets Record Alpha' in json_text
    assert "# Storage Buckets Export" in md_text
