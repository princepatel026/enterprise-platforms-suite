"""Analytics and exporter tests for Orders."""
from __future__ import annotations

from app.analytics.metrics.orders import OrderRecordAnalytics
from app.domain.models.orders import OrderRecord
from app.infrastructure.exporters.orders import export_csv, export_json, export_markdown


def test_orders_analytics_summary_and_buckets() -> None:
    items = [
        OrderRecord(id=1, **{'name': 'Orders Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Orders.'}),
        OrderRecord(id=2, **{'name': 'Orders Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Orders.'}),
    ]
    summary = OrderRecordAnalytics.summarize(items)
    assert summary["module"] == "orders"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 50
    assert isinstance(summary["status_breakdown"], dict)
    top = OrderRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OrderRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OrderRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_orders_exporters() -> None:
    items = [OrderRecord(id=1, **{'name': 'Orders Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Orders.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Orders Record Alpha' in json_text
    assert "# Orders Export" in md_text
