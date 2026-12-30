"""Analytics and exporter tests for CI/CD Pipelines."""
from __future__ import annotations

from app.analytics.metrics.pipelines import CiPipelineAnalytics
from app.domain.models.pipelines import CiPipeline
from app.infrastructure.exporters.pipelines import export_csv, export_json, export_markdown


def test_pipelines_analytics_summary_and_buckets() -> None:
    items = [
        CiPipeline(id=1, **{'name': 'CI/CD Pipelines Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for CI/CD Pipelines.'}),
        CiPipeline(id=2, **{'name': 'CI/CD Pipelines Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for CI/CD Pipelines.'}),
    ]
    summary = CiPipelineAnalytics.summarize(items)
    assert summary["module"] == "pipelines"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 38
    assert isinstance(summary["status_breakdown"], dict)
    top = CiPipelineAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CiPipelineAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CiPipelineAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_pipelines_exporters() -> None:
    items = [CiPipeline(id=1, **{'name': 'CI/CD Pipelines Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for CI/CD Pipelines.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'CI/CD Pipelines Record Alpha' in json_text
    assert "# CI/CD Pipelines Export" in md_text
