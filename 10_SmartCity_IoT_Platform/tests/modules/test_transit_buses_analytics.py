"""Analytics and exporter tests for City Buses."""
from __future__ import annotations

from app.analytics.metrics.transit_buses import TransitBusAnalytics
from app.domain.models.transit_buses import TransitBus
from app.infrastructure.exporters.transit_buses import export_csv, export_json, export_markdown


def test_transit_buses_analytics_summary_and_buckets() -> None:
    items = [
        TransitBus(id=1, **{'name': 'City Buses Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for City Buses.'}),
        TransitBus(id=2, **{'name': 'City Buses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for City Buses.'}),
    ]
    summary = TransitBusAnalytics.summarize(items)
    assert summary["module"] == "transit_buses"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 44
    assert isinstance(summary["status_breakdown"], dict)
    top = TransitBusAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TransitBusAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TransitBusAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_transit_buses_exporters() -> None:
    items = [TransitBus(id=1, **{'name': 'City Buses Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for City Buses.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'City Buses Record Alpha' in json_text
    assert "# City Buses Export" in md_text
