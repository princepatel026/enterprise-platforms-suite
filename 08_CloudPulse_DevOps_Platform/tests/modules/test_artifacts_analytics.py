"""Analytics and exporter tests for Image Registry."""
from __future__ import annotations

from app.analytics.metrics.artifacts import ContainerImageAnalytics
from app.domain.models.artifacts import ContainerImage
from app.infrastructure.exporters.artifacts import export_csv, export_json, export_markdown


def test_artifacts_analytics_summary_and_buckets() -> None:
    items = [
        ContainerImage(id=1, **{'name': 'Image Registry Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Image Registry.'}),
        ContainerImage(id=2, **{'name': 'Image Registry Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Image Registry.'}),
    ]
    summary = ContainerImageAnalytics.summarize(items)
    assert summary["module"] == "artifacts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 44
    assert isinstance(summary["status_breakdown"], dict)
    top = ContainerImageAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ContainerImageAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ContainerImageAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_artifacts_exporters() -> None:
    items = [ContainerImage(id=1, **{'name': 'Image Registry Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Image Registry.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Image Registry Record Alpha' in json_text
    assert "# Image Registry Export" in md_text
