"""Analytics and exporter tests for Office Locations."""
from __future__ import annotations

from app.analytics.metrics.locations import OfficeLocationAnalytics
from app.domain.models.locations import OfficeLocation
from app.infrastructure.exporters.locations import export_csv, export_json, export_markdown


def test_locations_analytics_summary_and_buckets() -> None:
    items = [
        OfficeLocation(id=1, **{'name': 'Office Locations Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Office Locations.'}),
        OfficeLocation(id=2, **{'name': 'Office Locations Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Office Locations.'}),
    ]
    summary = OfficeLocationAnalytics.summarize(items)
    assert summary["module"] == "locations"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 29
    assert isinstance(summary["status_breakdown"], dict)
    top = OfficeLocationAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OfficeLocationAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OfficeLocationAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_locations_exporters() -> None:
    items = [OfficeLocation(id=1, **{'name': 'Office Locations Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Office Locations.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Office Locations Record Alpha' in json_text
    assert "# Office Locations Export" in md_text
