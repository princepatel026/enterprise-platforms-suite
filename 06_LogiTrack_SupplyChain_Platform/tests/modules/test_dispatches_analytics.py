"""Analytics and exporter tests for Dispatches."""
from __future__ import annotations

from app.analytics.metrics.dispatches import DispatchJobAnalytics
from app.domain.models.dispatches import DispatchJob
from app.infrastructure.exporters.dispatches import export_csv, export_json, export_markdown


def test_dispatches_analytics_summary_and_buckets() -> None:
    items = [
        DispatchJob(id=1, **{'name': 'Dispatches Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Dispatches.'}),
        DispatchJob(id=2, **{'name': 'Dispatches Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Dispatches.'}),
    ]
    summary = DispatchJobAnalytics.summarize(items)
    assert summary["module"] == "dispatches"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 50
    assert isinstance(summary["status_breakdown"], dict)
    top = DispatchJobAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DispatchJobAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DispatchJobAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_dispatches_exporters() -> None:
    items = [DispatchJob(id=1, **{'name': 'Dispatches Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Dispatches.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Dispatches Record Alpha' in json_text
    assert "# Dispatches Export" in md_text
