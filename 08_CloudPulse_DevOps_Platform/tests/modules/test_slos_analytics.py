"""Analytics and exporter tests for SLOs & Error Budgets."""
from __future__ import annotations

from app.analytics.metrics.slos import SloObjectiveAnalytics
from app.domain.models.slos import SloObjective
from app.infrastructure.exporters.slos import export_csv, export_json, export_markdown


def test_slos_analytics_summary_and_buckets() -> None:
    items = [
        SloObjective(id=1, **{'name': 'SLOs & Error Budgets Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for SLOs & Error Budgets.'}),
        SloObjective(id=2, **{'name': 'SLOs & Error Budgets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for SLOs & Error Budgets.'}),
    ]
    summary = SloObjectiveAnalytics.summarize(items)
    assert summary["module"] == "slos"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 74
    assert isinstance(summary["status_breakdown"], dict)
    top = SloObjectiveAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SloObjectiveAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SloObjectiveAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_slos_exporters() -> None:
    items = [SloObjective(id=1, **{'name': 'SLOs & Error Budgets Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for SLOs & Error Budgets.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'SLOs & Error Budgets Record Alpha' in json_text
    assert "# SLOs & Error Budgets Export" in md_text
