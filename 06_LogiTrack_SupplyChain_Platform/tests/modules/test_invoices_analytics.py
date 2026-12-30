"""Analytics and exporter tests for Freight Billing."""
from __future__ import annotations

from app.analytics.metrics.invoices import FreightInvoiceAnalytics
from app.domain.models.invoices import FreightInvoice
from app.infrastructure.exporters.invoices import export_csv, export_json, export_markdown


def test_invoices_analytics_summary_and_buckets() -> None:
    items = [
        FreightInvoice(id=1, **{'name': 'Freight Billing Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Freight Billing.'}),
        FreightInvoice(id=2, **{'name': 'Freight Billing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Freight Billing.'}),
    ]
    summary = FreightInvoiceAnalytics.summarize(items)
    assert summary["module"] == "invoices"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 110
    assert isinstance(summary["status_breakdown"], dict)
    top = FreightInvoiceAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FreightInvoiceAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FreightInvoiceAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_invoices_exporters() -> None:
    items = [FreightInvoice(id=1, **{'name': 'Freight Billing Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Freight Billing.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Freight Billing Record Alpha' in json_text
    assert "# Freight Billing Export" in md_text
