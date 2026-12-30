"""Analytics and exporter tests for Campaigns."""
from __future__ import annotations

from app.analytics.metrics.campaigns import PromoCampaignAnalytics
from app.domain.models.campaigns import PromoCampaign
from app.infrastructure.exporters.campaigns import export_csv, export_json, export_markdown


def test_campaigns_analytics_summary_and_buckets() -> None:
    items = [
        PromoCampaign(id=1, **{'name': 'Campaigns Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Campaigns.'}),
        PromoCampaign(id=2, **{'name': 'Campaigns Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Campaigns.'}),
    ]
    summary = PromoCampaignAnalytics.summarize(items)
    assert summary["module"] == "campaigns"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 65
    assert isinstance(summary["status_breakdown"], dict)
    top = PromoCampaignAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PromoCampaignAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PromoCampaignAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_campaigns_exporters() -> None:
    items = [PromoCampaign(id=1, **{'name': 'Campaigns Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Campaigns.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Campaigns Record Alpha' in json_text
    assert "# Campaigns Export" in md_text
