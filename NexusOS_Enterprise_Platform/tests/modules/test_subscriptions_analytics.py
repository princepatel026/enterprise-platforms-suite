"""Analytics and exporter tests for Subscription Tracker."""
from __future__ import annotations

from app.analytics.metrics.subscriptions import SubscriptionAnalytics
from app.domain.models.subscriptions import Subscription
from app.infrastructure.exporters.subscriptions import export_csv, export_json, export_markdown


def test_subscriptions_analytics_summary_and_buckets() -> None:
    items = [
        Subscription(id=1, **{'name': 'GitHub Pro', 'category': 'developer', 'status': 'active', 'monthly_cents': 400, 'seats': 1, 'renewal_day': 12, 'priority': 2, 'notes': 'Annual billed'}),
        Subscription(id=2, **{'name': 'Design Tool Trial', 'category': 'design', 'status': 'trial', 'monthly_cents': 1200, 'seats': 3, 'renewal_day': 28, 'priority': 3, 'notes': 'Review before renewal'}),
    ]
    summary = SubscriptionAnalytics.summarize(items)
    assert summary["module"] == "subscriptions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 1600
    assert isinstance(summary["status_breakdown"], dict)
    top = SubscriptionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SubscriptionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SubscriptionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_subscriptions_exporters() -> None:
    items = [Subscription(id=1, **{'name': 'GitHub Pro', 'category': 'developer', 'status': 'active', 'monthly_cents': 400, 'seats': 1, 'renewal_day': 12, 'priority': 2, 'notes': 'Annual billed'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'GitHub Pro' in json_text
    assert "# Subscription Tracker Export" in md_text
