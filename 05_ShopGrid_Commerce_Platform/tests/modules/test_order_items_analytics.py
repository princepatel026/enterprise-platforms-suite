"""Analytics and exporter tests for Order Lines."""
from __future__ import annotations

from app.analytics.metrics.order_items import OrderLineAnalytics
from app.domain.models.order_items import OrderLine
from app.infrastructure.exporters.order_items import export_csv, export_json, export_markdown


def test_order_items_analytics_summary_and_buckets() -> None:
    items = [
        OrderLine(id=1, **{'name': 'Order Lines Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Order Lines.'}),
        OrderLine(id=2, **{'name': 'Order Lines Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Order Lines.'}),
    ]
    summary = OrderLineAnalytics.summarize(items)
    assert summary["module"] == "order_items"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 53
    assert isinstance(summary["status_breakdown"], dict)
    top = OrderLineAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OrderLineAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OrderLineAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_order_items_exporters() -> None:
    items = [OrderLine(id=1, **{'name': 'Order Lines Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Order Lines.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Order Lines Record Alpha' in json_text
    assert "# Order Lines Export" in md_text
