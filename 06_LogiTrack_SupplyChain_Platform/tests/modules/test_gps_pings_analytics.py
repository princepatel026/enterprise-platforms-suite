"""Analytics and exporter tests for GPS Pings."""
from __future__ import annotations

from app.analytics.metrics.gps_pings import GpsCheckpointAnalytics
from app.domain.models.gps_pings import GpsCheckpoint
from app.infrastructure.exporters.gps_pings import export_csv, export_json, export_markdown


def test_gps_pings_analytics_summary_and_buckets() -> None:
    items = [
        GpsCheckpoint(id=1, **{'name': 'GPS Pings Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for GPS Pings.'}),
        GpsCheckpoint(id=2, **{'name': 'GPS Pings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for GPS Pings.'}),
    ]
    summary = GpsCheckpointAnalytics.summarize(items)
    assert summary["module"] == "gps_pings"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 101
    assert isinstance(summary["status_breakdown"], dict)
    top = GpsCheckpointAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = GpsCheckpointAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = GpsCheckpointAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_gps_pings_exporters() -> None:
    items = [GpsCheckpoint(id=1, **{'name': 'GPS Pings Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for GPS Pings.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'GPS Pings Record Alpha' in json_text
    assert "# GPS Pings Export" in md_text
