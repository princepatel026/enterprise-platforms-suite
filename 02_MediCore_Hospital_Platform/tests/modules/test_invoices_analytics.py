"""Analytics and exporter tests for Patient Billing."""
from __future__ import annotations

from app.analytics.metrics.invoices import HospitalInvoiceAnalytics
from app.domain.models.invoices import HospitalInvoice
from app.infrastructure.exporters.invoices import export_csv, export_json, export_markdown


def test_invoices_analytics_summary_and_buckets() -> None:
    items = [
        HospitalInvoice(id=1, **{'name': 'Patient Billing Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Patient Billing.'}),
        HospitalInvoice(id=2, **{'name': 'Patient Billing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Patient Billing.'}),
    ]
    summary = HospitalInvoiceAnalytics.summarize(items)
    assert summary["module"] == "invoices"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 92
    assert isinstance(summary["status_breakdown"], dict)
    top = HospitalInvoiceAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HospitalInvoiceAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HospitalInvoiceAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_invoices_exporters() -> None:
    items = [HospitalInvoice(id=1, **{'name': 'Patient Billing Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Patient Billing.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Patient Billing Record Alpha' in json_text
    assert "# Patient Billing Export" in md_text
