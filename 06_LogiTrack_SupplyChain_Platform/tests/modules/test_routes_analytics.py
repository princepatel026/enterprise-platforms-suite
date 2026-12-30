"""Analytics and exporter tests for Routes."""
from __future__ import annotations

from app.analytics.metrics.routes import TransitRouteAnalytics
from app.domain.models.routes import TransitRoute
from app.infrastructure.exporters.routes import export_csv, export_json, export_markdown


def test_routes_analytics_summary_and_buckets() -> None:
    items = [
        TransitRoute(id=1, **{'name': 'Routes Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Routes.'}),
        TransitRoute(id=2, **{'name': 'Routes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Routes.'}),
    ]
    summary = TransitRouteAnalytics.summarize(items)
    assert summary["module"] == "routes"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 44
    assert isinstance(summary["status_breakdown"], dict)
    top = TransitRouteAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TransitRouteAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TransitRouteAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_routes_exporters() -> None:
    items = [TransitRoute(id=1, **{'name': 'Routes Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Routes.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Routes Record Alpha' in json_text
    assert "# Routes Export" in md_text
