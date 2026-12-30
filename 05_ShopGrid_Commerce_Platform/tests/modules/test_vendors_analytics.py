"""Analytics and exporter tests for Vendors."""
from __future__ import annotations

from app.analytics.metrics.vendors import VendorAccountAnalytics
from app.domain.models.vendors import VendorAccount
from app.infrastructure.exporters.vendors import export_csv, export_json, export_markdown


def test_vendors_analytics_summary_and_buckets() -> None:
    items = [
        VendorAccount(id=1, **{'name': 'Vendors Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Vendors.'}),
        VendorAccount(id=2, **{'name': 'Vendors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Vendors.'}),
    ]
    summary = VendorAccountAnalytics.summarize(items)
    assert summary["module"] == "vendors"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 32
    assert isinstance(summary["status_breakdown"], dict)
    top = VendorAccountAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = VendorAccountAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = VendorAccountAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_vendors_exporters() -> None:
    items = [VendorAccount(id=1, **{'name': 'Vendors Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Vendors.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Vendors Record Alpha' in json_text
    assert "# Vendors Export" in md_text
