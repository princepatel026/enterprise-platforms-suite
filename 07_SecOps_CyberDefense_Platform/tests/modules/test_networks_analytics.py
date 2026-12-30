"""Analytics and exporter tests for Network Zones."""
from __future__ import annotations

from app.analytics.metrics.networks import NetworkZoneAnalytics
from app.domain.models.networks import NetworkZone
from app.infrastructure.exporters.networks import export_csv, export_json, export_markdown


def test_networks_analytics_summary_and_buckets() -> None:
    items = [
        NetworkZone(id=1, **{'name': 'Network Zones Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Network Zones.'}),
        NetworkZone(id=2, **{'name': 'Network Zones Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Network Zones.'}),
    ]
    summary = NetworkZoneAnalytics.summarize(items)
    assert summary["module"] == "networks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 35
    assert isinstance(summary["status_breakdown"], dict)
    top = NetworkZoneAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = NetworkZoneAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = NetworkZoneAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_networks_exporters() -> None:
    items = [NetworkZone(id=1, **{'name': 'Network Zones Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Network Zones.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Network Zones Record Alpha' in json_text
    assert "# Network Zones Export" in md_text
