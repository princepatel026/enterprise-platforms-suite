"""Analytics and exporter tests for Cache Nodes."""
from __future__ import annotations

from app.analytics.metrics.caches import CacheClusterAnalytics
from app.domain.models.caches import CacheCluster
from app.infrastructure.exporters.caches import export_csv, export_json, export_markdown


def test_caches_analytics_summary_and_buckets() -> None:
    items = [
        CacheCluster(id=1, **{'name': 'Cache Nodes Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Cache Nodes.'}),
        CacheCluster(id=2, **{'name': 'Cache Nodes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Cache Nodes.'}),
    ]
    summary = CacheClusterAnalytics.summarize(items)
    assert summary["module"] == "caches"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 65
    assert isinstance(summary["status_breakdown"], dict)
    top = CacheClusterAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CacheClusterAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CacheClusterAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_caches_exporters() -> None:
    items = [CacheCluster(id=1, **{'name': 'Cache Nodes Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Cache Nodes.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Cache Nodes Record Alpha' in json_text
    assert "# Cache Nodes Export" in md_text
