"""Analytics and exporter tests for Loading Docks."""
from __future__ import annotations

from app.analytics.metrics.docks import LoadingDockAnalytics
from app.domain.models.docks import LoadingDock
from app.infrastructure.exporters.docks import export_csv, export_json, export_markdown


def test_docks_analytics_summary_and_buckets() -> None:
    items = [
        LoadingDock(id=1, **{'name': 'Loading Docks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Loading Docks.'}),
        LoadingDock(id=2, **{'name': 'Loading Docks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Loading Docks.'}),
    ]
    summary = LoadingDockAnalytics.summarize(items)
    assert summary["module"] == "docks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 32
    assert isinstance(summary["status_breakdown"], dict)
    top = LoadingDockAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LoadingDockAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LoadingDockAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_docks_exporters() -> None:
    items = [LoadingDock(id=1, **{'name': 'Loading Docks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Loading Docks.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Loading Docks Record Alpha' in json_text
    assert "# Loading Docks Export" in md_text
