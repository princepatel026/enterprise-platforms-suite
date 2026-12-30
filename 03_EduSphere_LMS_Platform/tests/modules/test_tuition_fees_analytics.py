"""Analytics and exporter tests for Tuition Fees."""
from __future__ import annotations

from app.analytics.metrics.tuition_fees import TuitionInvoiceAnalytics
from app.domain.models.tuition_fees import TuitionInvoice
from app.infrastructure.exporters.tuition_fees import export_csv, export_json, export_markdown


def test_tuition_fees_analytics_summary_and_buckets() -> None:
    items = [
        TuitionInvoice(id=1, **{'name': 'Tuition Fees Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Tuition Fees.'}),
        TuitionInvoice(id=2, **{'name': 'Tuition Fees Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Tuition Fees.'}),
    ]
    summary = TuitionInvoiceAnalytics.summarize(items)
    assert summary["module"] == "tuition_fees"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 68
    assert isinstance(summary["status_breakdown"], dict)
    top = TuitionInvoiceAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TuitionInvoiceAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TuitionInvoiceAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_tuition_fees_exporters() -> None:
    items = [TuitionInvoice(id=1, **{'name': 'Tuition Fees Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Tuition Fees.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Tuition Fees Record Alpha' in json_text
    assert "# Tuition Fees Export" in md_text
