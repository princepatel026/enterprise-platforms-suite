"""Analytics and exporter tests for Worker Nodes."""
from __future__ import annotations

from app.analytics.metrics.nodes import WorkerNodeAnalytics
from app.domain.models.nodes import WorkerNode
from app.infrastructure.exporters.nodes import export_csv, export_json, export_markdown


def test_nodes_analytics_summary_and_buckets() -> None:
    items = [
        WorkerNode(id=1, **{'name': 'Worker Nodes Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Worker Nodes.'}),
        WorkerNode(id=2, **{'name': 'Worker Nodes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Worker Nodes.'}),
    ]
    summary = WorkerNodeAnalytics.summarize(items)
    assert summary["module"] == "nodes"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 23
    assert isinstance(summary["status_breakdown"], dict)
    top = WorkerNodeAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WorkerNodeAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WorkerNodeAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_nodes_exporters() -> None:
    items = [WorkerNode(id=1, **{'name': 'Worker Nodes Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Worker Nodes.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Worker Nodes Record Alpha' in json_text
    assert "# Worker Nodes Export" in md_text
