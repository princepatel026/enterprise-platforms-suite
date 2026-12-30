"""Analytics and exporter tests for Pick Tasks."""
from __future__ import annotations

from app.analytics.metrics.picks import PickTaskAnalytics
from app.domain.models.picks import PickTask
from app.infrastructure.exporters.picks import export_csv, export_json, export_markdown


def test_picks_analytics_summary_and_buckets() -> None:
    items = [
        PickTask(id=1, **{'name': 'Pick Tasks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Pick Tasks.'}),
        PickTask(id=2, **{'name': 'Pick Tasks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Pick Tasks.'}),
    ]
    summary = PickTaskAnalytics.summarize(items)
    assert summary["module"] == "picks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 77
    assert isinstance(summary["status_breakdown"], dict)
    top = PickTaskAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PickTaskAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PickTaskAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_picks_exporters() -> None:
    items = [PickTask(id=1, **{'name': 'Pick Tasks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Pick Tasks.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Pick Tasks Record Alpha' in json_text
    assert "# Pick Tasks Export" in md_text
