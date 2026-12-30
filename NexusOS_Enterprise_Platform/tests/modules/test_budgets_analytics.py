"""Analytics and exporter tests for Budget Planner."""
from __future__ import annotations

from app.analytics.metrics.budgets import BudgetPlanAnalytics
from app.domain.models.budgets import BudgetPlan
from app.infrastructure.exporters.budgets import export_csv, export_json, export_markdown


def test_budgets_analytics_summary_and_buckets() -> None:
    items = [
        BudgetPlan(id=1, **{'name': 'Groceries Monthly Budget', 'category': 'household', 'status': 'active', 'spent_cents': 28000, 'rollover_cents': 3000, 'limit_cents': 50000, 'priority': 2, 'notes': 'Monthly food cap'}),
        BudgetPlan(id=2, **{'name': 'Software Tools Budget', 'category': 'engineering', 'status': 'warning', 'spent_cents': 19000, 'rollover_cents': 0, 'limit_cents': 20000, 'priority': 1, 'notes': 'SaaS renewals'}),
    ]
    summary = BudgetPlanAnalytics.summarize(items)
    assert summary["module"] == "budgets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 47000
    assert isinstance(summary["status_breakdown"], dict)
    top = BudgetPlanAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BudgetPlanAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BudgetPlanAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_budgets_exporters() -> None:
    items = [BudgetPlan(id=1, **{'name': 'Groceries Monthly Budget', 'category': 'household', 'status': 'active', 'spent_cents': 28000, 'rollover_cents': 3000, 'limit_cents': 50000, 'priority': 2, 'notes': 'Monthly food cap'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Groceries Monthly Budget' in json_text
    assert "# Budget Planner Export" in md_text
