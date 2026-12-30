"""Analytics and exporter tests for Hostel Rooms."""
from __future__ import annotations

from app.analytics.metrics.hostels import HostelRoomAnalytics
from app.domain.models.hostels import HostelRoom
from app.infrastructure.exporters.hostels import export_csv, export_json, export_markdown


def test_hostels_analytics_summary_and_buckets() -> None:
    items = [
        HostelRoom(id=1, **{'name': 'Hostel Rooms Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Hostel Rooms.'}),
        HostelRoom(id=2, **{'name': 'Hostel Rooms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Hostel Rooms.'}),
    ]
    summary = HostelRoomAnalytics.summarize(items)
    assert summary["module"] == "hostels"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 74
    assert isinstance(summary["status_breakdown"], dict)
    top = HostelRoomAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HostelRoomAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HostelRoomAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_hostels_exporters() -> None:
    items = [HostelRoom(id=1, **{'name': 'Hostel Rooms Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Hostel Rooms.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Hostel Rooms Record Alpha' in json_text
    assert "# Hostel Rooms Export" in md_text
