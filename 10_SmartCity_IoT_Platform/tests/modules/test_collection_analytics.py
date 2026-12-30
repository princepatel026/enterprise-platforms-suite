"""Analytics and exporter tests for Waste Routes."""
from __future__ import annotations

from app.analytics.metrics.collection import WasteRouteAnalytics
from app.domain.models.collection import WasteRoute
from app.infrastructure.exporters.collection import export_csv, export_json, export_markdown


def test_collection_analytics_summary_and_buckets() -> None:
    items = [
        WasteRoute(id=1, **{'name': 'Waste Routes Record Alpha', 'category': 'sanitation', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Waste Routes.'}),
        WasteRoute(id=2, **{'name': 'Waste Routes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Waste Routes.'}),
    ]
    summary = WasteRouteAnalytics.summarize(items)
    assert summary["module"] == "collection"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 83
    assert isinstance(summary["status_breakdown"], dict)
    top = WasteRouteAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WasteRouteAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WasteRouteAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_collection_exporters() -> None:
    items = [WasteRoute(id=1, **{'name': 'Waste Routes Record Alpha', 'category': 'sanitation', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Waste Routes.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Waste Routes Record Alpha' in json_text
    assert "# Waste Routes Export" in md_text
