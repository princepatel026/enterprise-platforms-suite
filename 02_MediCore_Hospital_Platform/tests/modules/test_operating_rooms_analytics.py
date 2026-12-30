"""Analytics and exporter tests for Operating Rooms."""
from __future__ import annotations

from app.analytics.metrics.operating_rooms import OperatingRoomAnalytics
from app.domain.models.operating_rooms import OperatingRoom
from app.infrastructure.exporters.operating_rooms import export_csv, export_json, export_markdown


def test_operating_rooms_analytics_summary_and_buckets() -> None:
    items = [
        OperatingRoom(id=1, **{'name': 'Operating Rooms Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Operating Rooms.'}),
        OperatingRoom(id=2, **{'name': 'Operating Rooms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Operating Rooms.'}),
    ]
    summary = OperatingRoomAnalytics.summarize(items)
    assert summary["module"] == "operating_rooms"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 65
    assert isinstance(summary["status_breakdown"], dict)
    top = OperatingRoomAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OperatingRoomAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OperatingRoomAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_operating_rooms_exporters() -> None:
    items = [OperatingRoom(id=1, **{'name': 'Operating Rooms Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Operating Rooms.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Operating Rooms Record Alpha' in json_text
    assert "# Operating Rooms Export" in md_text
