"""Analytics and exporter tests for Threat Actors."""
from __future__ import annotations

from app.analytics.metrics.threats import ThreatCampaignAnalytics
from app.domain.models.threats import ThreatCampaign
from app.infrastructure.exporters.threats import export_csv, export_json, export_markdown


def test_threats_analytics_summary_and_buckets() -> None:
    items = [
        ThreatCampaign(id=1, **{'name': 'Threat Actors Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Threat Actors.'}),
        ThreatCampaign(id=2, **{'name': 'Threat Actors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Threat Actors.'}),
    ]
    summary = ThreatCampaignAnalytics.summarize(items)
    assert summary["module"] == "threats"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 62
    assert isinstance(summary["status_breakdown"], dict)
    top = ThreatCampaignAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ThreatCampaignAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ThreatCampaignAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_threats_exporters() -> None:
    items = [ThreatCampaign(id=1, **{'name': 'Threat Actors Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Threat Actors.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Threat Actors Record Alpha' in json_text
    assert "# Threat Actors Export" in md_text
