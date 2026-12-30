"""Analytics and exporter tests for Expense Tracker."""
from __future__ import annotations

from app.analytics.metrics.expenses import ExpenseAnalytics
from app.domain.models.expenses import Expense
from app.infrastructure.exporters.expenses import export_csv, export_json, export_markdown


def test_expenses_analytics_summary_and_buckets() -> None:
    items = [
        Expense(id=1, **{'name': 'Cloud Hosting Invoice', 'category': 'infrastructure', 'status': 'approved', 'amount_cents': 4900, 'tax_percent': 18, 'budget_cents': 20000, 'priority': 2, 'notes': 'Monthly compute'}),
        Expense(id=2, **{'name': 'Office Supplies', 'category': 'operations', 'status': 'pending', 'amount_cents': 2350, 'tax_percent': 10, 'budget_cents': 10000, 'priority': 4, 'notes': 'Notebooks and pens'}),
    ]
    summary = ExpenseAnalytics.summarize(items)
    assert summary["module"] == "expenses"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 7250
    assert isinstance(summary["status_breakdown"], dict)
    top = ExpenseAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ExpenseAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ExpenseAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_expenses_exporters() -> None:
    items = [Expense(id=1, **{'name': 'Cloud Hosting Invoice', 'category': 'infrastructure', 'status': 'approved', 'amount_cents': 4900, 'tax_percent': 18, 'budget_cents': 20000, 'priority': 2, 'notes': 'Monthly compute'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Cloud Hosting Invoice' in json_text
    assert "# Expense Tracker Export" in md_text
