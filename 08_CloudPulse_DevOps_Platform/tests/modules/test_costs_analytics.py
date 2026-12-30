"""Analytics and exporter tests for FinOps Costs."""
from __future__ import annotations

from app.analytics.metrics.costs import CloudCostAnalytics
from app.domain.models.costs import CloudCost
from app.infrastructure.exporters.costs import export_csv, export_json, export_markdown


def test_costs_analytics_summary_and_buckets() -> None:
    items = [
        CloudCost(id=1, **{'name': 'FinOps Costs Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for FinOps Costs.'}),
        CloudCost(id=2, **{'name': 'FinOps Costs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for FinOps Costs.'}),
    ]
    summary = CloudCostAnalytics.summarize(items)
    assert summary["module"] == "costs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 107
    assert isinstance(summary["status_breakdown"], dict)
    top = CloudCostAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CloudCostAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CloudCostAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_costs_exporters() -> None:
    items = [CloudCost(id=1, **{'name': 'FinOps Costs Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for FinOps Costs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'FinOps Costs Record Alpha' in json_text
    assert "# FinOps Costs Export" in md_text
