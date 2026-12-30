"""Analytics and exporter tests for Payments."""
from __future__ import annotations

from app.analytics.metrics.payments import OrderPaymentAnalytics
from app.domain.models.payments import OrderPayment
from app.infrastructure.exporters.payments import export_csv, export_json, export_markdown


def test_payments_analytics_summary_and_buckets() -> None:
    items = [
        OrderPayment(id=1, **{'name': 'Payments Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Payments.'}),
        OrderPayment(id=2, **{'name': 'Payments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Payments.'}),
    ]
    summary = OrderPaymentAnalytics.summarize(items)
    assert summary["module"] == "payments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 56
    assert isinstance(summary["status_breakdown"], dict)
    top = OrderPaymentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OrderPaymentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OrderPaymentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_payments_exporters() -> None:
    items = [OrderPayment(id=1, **{'name': 'Payments Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Payments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Payments Record Alpha' in json_text
    assert "# Payments Export" in md_text
