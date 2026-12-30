"""Analytics and exporter tests for Merchants."""
from __future__ import annotations

from app.analytics.metrics.merchants import MerchantProfileAnalytics
from app.domain.models.merchants import MerchantProfile
from app.infrastructure.exporters.merchants import export_csv, export_json, export_markdown


def test_merchants_analytics_summary_and_buckets() -> None:
    items = [
        MerchantProfile(id=1, **{'name': 'Merchants Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Merchants.'}),
        MerchantProfile(id=2, **{'name': 'Merchants Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Merchants.'}),
    ]
    summary = MerchantProfileAnalytics.summarize(items)
    assert summary["module"] == "merchants"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 95
    assert isinstance(summary["status_breakdown"], dict)
    top = MerchantProfileAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = MerchantProfileAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = MerchantProfileAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_merchants_exporters() -> None:
    items = [MerchantProfile(id=1, **{'name': 'Merchants Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Merchants.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Merchants Record Alpha' in json_text
    assert "# Merchants Export" in md_text
