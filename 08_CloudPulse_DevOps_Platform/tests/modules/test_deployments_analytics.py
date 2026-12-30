"""Analytics and exporter tests for Deployments."""
from __future__ import annotations

from app.analytics.metrics.deployments import DeployRunAnalytics
from app.domain.models.deployments import DeployRun
from app.infrastructure.exporters.deployments import export_csv, export_json, export_markdown


def test_deployments_analytics_summary_and_buckets() -> None:
    items = [
        DeployRun(id=1, **{'name': 'Deployments Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Deployments.'}),
        DeployRun(id=2, **{'name': 'Deployments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Deployments.'}),
    ]
    summary = DeployRunAnalytics.summarize(items)
    assert summary["module"] == "deployments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 32
    assert isinstance(summary["status_breakdown"], dict)
    top = DeployRunAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DeployRunAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DeployRunAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_deployments_exporters() -> None:
    items = [DeployRun(id=1, **{'name': 'Deployments Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Deployments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Deployments Record Alpha' in json_text
    assert "# Deployments Export" in md_text
