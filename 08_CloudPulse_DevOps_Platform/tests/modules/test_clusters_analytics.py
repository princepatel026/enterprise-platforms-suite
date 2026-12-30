"""Analytics and exporter tests for Clusters."""
from __future__ import annotations

from app.analytics.metrics.clusters import K8sClusterAnalytics
from app.domain.models.clusters import K8sCluster
from app.infrastructure.exporters.clusters import export_csv, export_json, export_markdown


def test_clusters_analytics_summary_and_buckets() -> None:
    items = [
        K8sCluster(id=1, **{'name': 'Clusters Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Clusters.'}),
        K8sCluster(id=2, **{'name': 'Clusters Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Clusters.'}),
    ]
    summary = K8sClusterAnalytics.summarize(items)
    assert summary["module"] == "clusters"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 20
    assert isinstance(summary["status_breakdown"], dict)
    top = K8sClusterAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = K8sClusterAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = K8sClusterAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_clusters_exporters() -> None:
    items = [K8sCluster(id=1, **{'name': 'Clusters Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Clusters.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Clusters Record Alpha' in json_text
    assert "# Clusters Export" in md_text
