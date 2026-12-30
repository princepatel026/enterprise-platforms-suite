"""Analytics and exporter tests for Build Jobs."""
from __future__ import annotations

from app.analytics.metrics.builds import BuildJobAnalytics
from app.domain.models.builds import BuildJob
from app.infrastructure.exporters.builds import export_csv, export_json, export_markdown


def test_builds_analytics_summary_and_buckets() -> None:
    items = [
        BuildJob(id=1, **{'name': 'Build Jobs Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Build Jobs.'}),
        BuildJob(id=2, **{'name': 'Build Jobs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Build Jobs.'}),
    ]
    summary = BuildJobAnalytics.summarize(items)
    assert summary["module"] == "builds"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 41
    assert isinstance(summary["status_breakdown"], dict)
    top = BuildJobAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BuildJobAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BuildJobAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_builds_exporters() -> None:
    items = [BuildJob(id=1, **{'name': 'Build Jobs Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Build Jobs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Build Jobs Record Alpha' in json_text
    assert "# Build Jobs Export" in md_text
