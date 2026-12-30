"""Analytics and exporter tests for Subscriptions."""
from __future__ import annotations

from app.analytics.metrics.subscriptions import RecurringPlanAnalytics
from app.domain.models.subscriptions import RecurringPlan
from app.infrastructure.exporters.subscriptions import export_csv, export_json, export_markdown


def test_subscriptions_analytics_summary_and_buckets() -> None:
    items = [
        RecurringPlan(id=1, **{'name': 'Subscriptions Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Subscriptions.'}),
        RecurringPlan(id=2, **{'name': 'Subscriptions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Subscriptions.'}),
    ]
    summary = RecurringPlanAnalytics.summarize(items)
    assert summary["module"] == "subscriptions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 107
    assert isinstance(summary["status_breakdown"], dict)
    top = RecurringPlanAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = RecurringPlanAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = RecurringPlanAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_subscriptions_exporters() -> None:
    items = [RecurringPlan(id=1, **{'name': 'Subscriptions Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Subscriptions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Subscriptions Record Alpha' in json_text
    assert "# Subscriptions Export" in md_text
