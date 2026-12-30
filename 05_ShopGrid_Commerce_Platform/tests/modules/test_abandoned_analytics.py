"""Analytics and exporter tests for Abandoned Carts."""
from __future__ import annotations

from app.analytics.metrics.abandoned import AbandonedCartAnalytics
from app.domain.models.abandoned import AbandonedCart
from app.infrastructure.exporters.abandoned import export_csv, export_json, export_markdown


def test_abandoned_analytics_summary_and_buckets() -> None:
    items = [
        AbandonedCart(id=1, **{'name': 'Abandoned Carts Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Abandoned Carts.'}),
        AbandonedCart(id=2, **{'name': 'Abandoned Carts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Abandoned Carts.'}),
    ]
    summary = AbandonedCartAnalytics.summarize(items)
    assert summary["module"] == "abandoned"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 116
    assert isinstance(summary["status_breakdown"], dict)
    top = AbandonedCartAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AbandonedCartAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AbandonedCartAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_abandoned_exporters() -> None:
    items = [AbandonedCart(id=1, **{'name': 'Abandoned Carts Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Abandoned Carts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Abandoned Carts Record Alpha' in json_text
    assert "# Abandoned Carts Export" in md_text
