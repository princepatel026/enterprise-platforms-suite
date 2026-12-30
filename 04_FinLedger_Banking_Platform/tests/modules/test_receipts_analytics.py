"""Analytics and exporter tests for Receipts."""
from __future__ import annotations

from app.analytics.metrics.receipts import ReceiptRecordAnalytics
from app.domain.models.receipts import ReceiptRecord
from app.infrastructure.exporters.receipts import export_csv, export_json, export_markdown


def test_receipts_analytics_summary_and_buckets() -> None:
    items = [
        ReceiptRecord(id=1, **{'name': 'Receipts Record Alpha', 'category': 'accounting', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Receipts.'}),
        ReceiptRecord(id=2, **{'name': 'Receipts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Receipts.'}),
    ]
    summary = ReceiptRecordAnalytics.summarize(items)
    assert summary["module"] == "receipts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 110
    assert isinstance(summary["status_breakdown"], dict)
    top = ReceiptRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ReceiptRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ReceiptRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_receipts_exporters() -> None:
    items = [ReceiptRecord(id=1, **{'name': 'Receipts Record Alpha', 'category': 'accounting', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Receipts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Receipts Record Alpha' in json_text
    assert "# Receipts Export" in md_text
