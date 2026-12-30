"""Analytics and exporter tests for Loyalty Points."""
from __future__ import annotations

from app.analytics.metrics.loyalty import LoyaltyLedgerAnalytics
from app.domain.models.loyalty import LoyaltyLedger
from app.infrastructure.exporters.loyalty import export_csv, export_json, export_markdown


def test_loyalty_analytics_summary_and_buckets() -> None:
    items = [
        LoyaltyLedger(id=1, **{'name': 'Loyalty Points Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Loyalty Points.'}),
        LoyaltyLedger(id=2, **{'name': 'Loyalty Points Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Loyalty Points.'}),
    ]
    summary = LoyaltyLedgerAnalytics.summarize(items)
    assert summary["module"] == "loyalty"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 71
    assert isinstance(summary["status_breakdown"], dict)
    top = LoyaltyLedgerAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LoyaltyLedgerAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LoyaltyLedgerAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_loyalty_exporters() -> None:
    items = [LoyaltyLedger(id=1, **{'name': 'Loyalty Points Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Loyalty Points.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Loyalty Points Record Alpha' in json_text
    assert "# Loyalty Points Export" in md_text
