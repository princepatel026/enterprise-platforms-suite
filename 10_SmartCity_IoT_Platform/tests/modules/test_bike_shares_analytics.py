"""Analytics and exporter tests for Bike Sharing."""
from __future__ import annotations

from app.analytics.metrics.bike_shares import BikeDockAnalytics
from app.domain.models.bike_shares import BikeDock
from app.infrastructure.exporters.bike_shares import export_csv, export_json, export_markdown


def test_bike_shares_analytics_summary_and_buckets() -> None:
    items = [
        BikeDock(id=1, **{'name': 'Bike Sharing Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Bike Sharing.'}),
        BikeDock(id=2, **{'name': 'Bike Sharing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Bike Sharing.'}),
    ]
    summary = BikeDockAnalytics.summarize(items)
    assert summary["module"] == "bike_shares"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 53
    assert isinstance(summary["status_breakdown"], dict)
    top = BikeDockAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BikeDockAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BikeDockAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_bike_shares_exporters() -> None:
    items = [BikeDock(id=1, **{'name': 'Bike Sharing Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Bike Sharing.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Bike Sharing Record Alpha' in json_text
    assert "# Bike Sharing Export" in md_text
