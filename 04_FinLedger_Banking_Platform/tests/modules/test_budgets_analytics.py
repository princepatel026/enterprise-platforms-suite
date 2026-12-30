"""Analytics and exporter tests for Budgets."""
from __future__ import annotations

from app.analytics.metrics.budgets import CostBudgetAnalytics
from app.domain.models.budgets import CostBudget
from app.infrastructure.exporters.budgets import export_csv, export_json, export_markdown


def test_budgets_analytics_summary_and_buckets() -> None:
    items = [
        CostBudget(id=1, **{'name': 'Budgets Record Alpha', 'category': 'accounting', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Budgets.'}),
        CostBudget(id=2, **{'name': 'Budgets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Budgets.'}),
    ]
    summary = CostBudgetAnalytics.summarize(items)
    assert summary["module"] == "budgets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 74
    assert isinstance(summary["status_breakdown"], dict)
    top = CostBudgetAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CostBudgetAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CostBudgetAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_budgets_exporters() -> None:
    items = [CostBudget(id=1, **{'name': 'Budgets Record Alpha', 'category': 'accounting', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Budgets.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Budgets Record Alpha' in json_text
    assert "# Budgets Export" in md_text
