"""Analytics and exporter tests for City Budgets."""
from __future__ import annotations

from app.analytics.metrics.budgets import DeptBudgetAnalytics
from app.domain.models.budgets import DeptBudget
from app.infrastructure.exporters.budgets import export_csv, export_json, export_markdown


def test_budgets_analytics_summary_and_buckets() -> None:
    items = [
        DeptBudget(id=1, **{'name': 'City Budgets Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for City Budgets.'}),
        DeptBudget(id=2, **{'name': 'City Budgets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for City Budgets.'}),
    ]
    summary = DeptBudgetAnalytics.summarize(items)
    assert summary["module"] == "budgets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 113
    assert isinstance(summary["status_breakdown"], dict)
    top = DeptBudgetAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DeptBudgetAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DeptBudgetAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_budgets_exporters() -> None:
    items = [DeptBudget(id=1, **{'name': 'City Budgets Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for City Budgets.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'City Budgets Record Alpha' in json_text
    assert "# City Budgets Export" in md_text
