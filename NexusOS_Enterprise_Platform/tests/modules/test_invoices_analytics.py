"""Analytics and exporter tests for Invoice Management."""
from __future__ import annotations

from app.analytics.metrics.invoices import InvoiceAnalytics
from app.domain.models.invoices import Invoice
from app.infrastructure.exporters.invoices import export_csv, export_json, export_markdown


def test_invoices_analytics_summary_and_buckets() -> None:
    items = [
        Invoice(id=1, **{'name': 'INV-2026-001 Acme Corp', 'category': 'consulting', 'status': 'sent', 'amount_cents': 150000, 'line_items': 4, 'due_days': 30, 'priority': 1, 'notes': 'Net-30 terms'}),
        Invoice(id=2, **{'name': 'INV-2026-002 Beta Ltd', 'category': 'retainer', 'status': 'paid', 'amount_cents': 85000, 'line_items': 2, 'due_days': 15, 'priority': 2, 'notes': 'Q4 support'}),
    ]
    summary = InvoiceAnalytics.summarize(items)
    assert summary["module"] == "invoices"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 235000
    assert isinstance(summary["status_breakdown"], dict)
    top = InvoiceAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = InvoiceAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = InvoiceAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_invoices_exporters() -> None:
    items = [Invoice(id=1, **{'name': 'INV-2026-001 Acme Corp', 'category': 'consulting', 'status': 'sent', 'amount_cents': 150000, 'line_items': 4, 'due_days': 30, 'priority': 1, 'notes': 'Net-30 terms'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'INV-2026-001 Acme Corp' in json_text
    assert "# Invoice Management Export" in md_text
