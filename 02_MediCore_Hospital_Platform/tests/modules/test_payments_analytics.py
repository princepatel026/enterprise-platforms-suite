"""Analytics and exporter tests for Payments."""
from __future__ import annotations

from app.analytics.metrics.payments import PaymentEntryAnalytics
from app.domain.models.payments import PaymentEntry
from app.infrastructure.exporters.payments import export_csv, export_json, export_markdown


def test_payments_analytics_summary_and_buckets() -> None:
    items = [
        PaymentEntry(id=1, **{'name': 'Payments Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Payments.'}),
        PaymentEntry(id=2, **{'name': 'Payments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Payments.'}),
    ]
    summary = PaymentEntryAnalytics.summarize(items)
    assert summary["module"] == "payments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 95
    assert isinstance(summary["status_breakdown"], dict)
    top = PaymentEntryAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PaymentEntryAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PaymentEntryAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_payments_exporters() -> None:
    items = [PaymentEntry(id=1, **{'name': 'Payments Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Payments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Payments Record Alpha' in json_text
    assert "# Payments Export" in md_text
