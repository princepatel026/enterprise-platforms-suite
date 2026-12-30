"""Analytics and exporter tests for Vendor Bills."""
from __future__ import annotations

from app.analytics.metrics.bills import VendorBillAnalytics
from app.domain.models.bills import VendorBill
from app.infrastructure.exporters.bills import export_csv, export_json, export_markdown


def test_bills_analytics_summary_and_buckets() -> None:
    items = [
        VendorBill(id=1, **{'name': 'Vendor Bills Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Vendor Bills.'}),
        VendorBill(id=2, **{'name': 'Vendor Bills Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Vendor Bills.'}),
    ]
    summary = VendorBillAnalytics.summarize(items)
    assert summary["module"] == "bills"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 71
    assert isinstance(summary["status_breakdown"], dict)
    top = VendorBillAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = VendorBillAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = VendorBillAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_bills_exporters() -> None:
    items = [VendorBill(id=1, **{'name': 'Vendor Bills Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Vendor Bills.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Vendor Bills Record Alpha' in json_text
    assert "# Vendor Bills Export" in md_text
