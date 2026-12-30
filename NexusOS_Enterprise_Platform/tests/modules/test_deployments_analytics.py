"""Analytics and exporter tests for Deployment Tracker."""
from __future__ import annotations

from app.analytics.metrics.deployments import DeploymentLogAnalytics
from app.domain.models.deployments import DeploymentLog
from app.infrastructure.exporters.deployments import export_csv, export_json, export_markdown


def test_deployments_analytics_summary_and_buckets() -> None:
    items = [
        DeploymentLog(id=1, **{'name': 'Release v1.0.0 Prod', 'category': 'production', 'status': 'succeeded', 'duration_seconds': 84, 'services_updated': 3, 'target_seconds': 120, 'priority': 1, 'notes': 'Zero-downtime rollout'}),
        DeploymentLog(id=2, **{'name': 'Staging Hotfix', 'category': 'staging', 'status': 'queued', 'duration_seconds': 0, 'services_updated': 1, 'target_seconds': 60, 'priority': 2, 'notes': 'Fix CSV header escaping'}),
    ]
    summary = DeploymentLogAnalytics.summarize(items)
    assert summary["module"] == "deployments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 84
    assert isinstance(summary["status_breakdown"], dict)
    top = DeploymentLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DeploymentLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DeploymentLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_deployments_exporters() -> None:
    items = [DeploymentLog(id=1, **{'name': 'Release v1.0.0 Prod', 'category': 'production', 'status': 'succeeded', 'duration_seconds': 84, 'services_updated': 3, 'target_seconds': 120, 'priority': 1, 'notes': 'Zero-downtime rollout'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Release v1.0.0 Prod' in json_text
    assert "# Deployment Tracker Export" in md_text
