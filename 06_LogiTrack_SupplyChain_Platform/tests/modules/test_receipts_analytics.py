"""Analytics and exporter tests for Goods Receipts."""
from __future__ import annotations

from app.analytics.metrics.receipts import GoodsReceiptAnalytics
from app.domain.models.receipts import GoodsReceipt
from app.infrastructure.exporters.receipts import export_csv, export_json, export_markdown


def test_receipts_analytics_summary_and_buckets() -> None:
    items = [
        GoodsReceipt(id=1, **{'name': 'Goods Receipts Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Goods Receipts.'}),
        GoodsReceipt(id=2, **{'name': 'Goods Receipts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Goods Receipts.'}),
    ]
    summary = GoodsReceiptAnalytics.summarize(items)
    assert summary["module"] == "receipts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 74
    assert isinstance(summary["status_breakdown"], dict)
    top = GoodsReceiptAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = GoodsReceiptAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = GoodsReceiptAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_receipts_exporters() -> None:
    items = [GoodsReceipt(id=1, **{'name': 'Goods Receipts Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Goods Receipts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Goods Receipts Record Alpha' in json_text
    assert "# Goods Receipts Export" in md_text
