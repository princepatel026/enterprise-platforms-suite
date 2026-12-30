"""Analytics and exporter tests for Route Stops."""
from __future__ import annotations

from app.analytics.metrics.stops import RouteStopAnalytics
from app.domain.models.stops import RouteStop
from app.infrastructure.exporters.stops import export_csv, export_json, export_markdown


def test_stops_analytics_summary_and_buckets() -> None:
    items = [
        RouteStop(id=1, **{'name': 'Route Stops Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Route Stops.'}),
        RouteStop(id=2, **{'name': 'Route Stops Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Route Stops.'}),
    ]
    summary = RouteStopAnalytics.summarize(items)
    assert summary["module"] == "stops"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 47
    assert isinstance(summary["status_breakdown"], dict)
    top = RouteStopAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = RouteStopAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = RouteStopAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_stops_exporters() -> None:
    items = [RouteStop(id=1, **{'name': 'Route Stops Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Route Stops.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Route Stops Record Alpha' in json_text
    assert "# Route Stops Export" in md_text
