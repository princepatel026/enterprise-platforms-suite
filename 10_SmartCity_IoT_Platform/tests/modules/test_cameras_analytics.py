"""Analytics and exporter tests for Traffic Cameras."""
from __future__ import annotations

from app.analytics.metrics.cameras import TrafficCamAnalytics
from app.domain.models.cameras import TrafficCam
from app.infrastructure.exporters.cameras import export_csv, export_json, export_markdown


def test_cameras_analytics_summary_and_buckets() -> None:
    items = [
        TrafficCam(id=1, **{'name': 'Traffic Cameras Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Traffic Cameras.'}),
        TrafficCam(id=2, **{'name': 'Traffic Cameras Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Traffic Cameras.'}),
    ]
    summary = TrafficCamAnalytics.summarize(items)
    assert summary["module"] == "cameras"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 86
    assert isinstance(summary["status_breakdown"], dict)
    top = TrafficCamAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TrafficCamAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TrafficCamAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_cameras_exporters() -> None:
    items = [TrafficCam(id=1, **{'name': 'Traffic Cameras Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Traffic Cameras.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Traffic Cameras Record Alpha' in json_text
    assert "# Traffic Cameras Export" in md_text
