"""Analytics and exporter tests for Patch Tracking."""
from __future__ import annotations

from app.analytics.metrics.patches import PatchTaskAnalytics
from app.domain.models.patches import PatchTask
from app.infrastructure.exporters.patches import export_csv, export_json, export_markdown


def test_patches_analytics_summary_and_buckets() -> None:
    items = [
        PatchTask(id=1, **{'name': 'Patch Tracking Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Patch Tracking.'}),
        PatchTask(id=2, **{'name': 'Patch Tracking Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Patch Tracking.'}),
    ]
    summary = PatchTaskAnalytics.summarize(items)
    assert summary["module"] == "patches"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 68
    assert isinstance(summary["status_breakdown"], dict)
    top = PatchTaskAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PatchTaskAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PatchTaskAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_patches_exporters() -> None:
    items = [PatchTask(id=1, **{'name': 'Patch Tracking Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Patch Tracking.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Patch Tracking Record Alpha' in json_text
    assert "# Patch Tracking Export" in md_text
