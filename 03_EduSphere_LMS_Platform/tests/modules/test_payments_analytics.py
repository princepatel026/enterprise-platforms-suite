"""Analytics and exporter tests for Fee Payments."""
from __future__ import annotations

from app.analytics.metrics.payments import FeePaymentAnalytics
from app.domain.models.payments import FeePayment
from app.infrastructure.exporters.payments import export_csv, export_json, export_markdown


def test_payments_analytics_summary_and_buckets() -> None:
    items = [
        FeePayment(id=1, **{'name': 'Fee Payments Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Fee Payments.'}),
        FeePayment(id=2, **{'name': 'Fee Payments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Fee Payments.'}),
    ]
    summary = FeePaymentAnalytics.summarize(items)
    assert summary["module"] == "payments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 71
    assert isinstance(summary["status_breakdown"], dict)
    top = FeePaymentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FeePaymentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FeePaymentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_payments_exporters() -> None:
    items = [FeePayment(id=1, **{'name': 'Fee Payments Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Fee Payments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Fee Payments Record Alpha' in json_text
    assert "# Fee Payments Export" in md_text
