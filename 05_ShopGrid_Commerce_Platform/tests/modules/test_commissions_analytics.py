"""Analytics and exporter tests for Commissions."""
from __future__ import annotations

from app.analytics.metrics.commissions import VendorPayoutAnalytics
from app.domain.models.commissions import VendorPayout
from app.infrastructure.exporters.commissions import export_csv, export_json, export_markdown


def test_commissions_analytics_summary_and_buckets() -> None:
    items = [
        VendorPayout(id=1, **{'name': 'Commissions Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Commissions.'}),
        VendorPayout(id=2, **{'name': 'Commissions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Commissions.'}),
    ]
    summary = VendorPayoutAnalytics.summarize(items)
    assert summary["module"] == "commissions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 110
    assert isinstance(summary["status_breakdown"], dict)
    top = VendorPayoutAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = VendorPayoutAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = VendorPayoutAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_commissions_exporters() -> None:
    items = [VendorPayout(id=1, **{'name': 'Commissions Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Commissions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Commissions Record Alpha' in json_text
    assert "# Commissions Export" in md_text
