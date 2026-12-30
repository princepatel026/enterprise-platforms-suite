"""Analytics and exporter tests for Affiliates."""
from __future__ import annotations

from app.analytics.metrics.affiliates import AffiliateLinkAnalytics
from app.domain.models.affiliates import AffiliateLink
from app.infrastructure.exporters.affiliates import export_csv, export_json, export_markdown


def test_affiliates_analytics_summary_and_buckets() -> None:
    items = [
        AffiliateLink(id=1, **{'name': 'Affiliates Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Affiliates.'}),
        AffiliateLink(id=2, **{'name': 'Affiliates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Affiliates.'}),
    ]
    summary = AffiliateLinkAnalytics.summarize(items)
    assert summary["module"] == "affiliates"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 113
    assert isinstance(summary["status_breakdown"], dict)
    top = AffiliateLinkAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AffiliateLinkAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AffiliateLinkAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_affiliates_exporters() -> None:
    items = [AffiliateLink(id=1, **{'name': 'Affiliates Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Affiliates.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Affiliates Record Alpha' in json_text
    assert "# Affiliates Export" in md_text
