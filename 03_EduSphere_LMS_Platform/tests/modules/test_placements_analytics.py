"""Analytics and exporter tests for Placements."""
from __future__ import annotations

from app.analytics.metrics.placements import PlacementDriveAnalytics
from app.domain.models.placements import PlacementDrive
from app.infrastructure.exporters.placements import export_csv, export_json, export_markdown


def test_placements_analytics_summary_and_buckets() -> None:
    items = [
        PlacementDrive(id=1, **{'name': 'Placements Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Placements.'}),
        PlacementDrive(id=2, **{'name': 'Placements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Placements.'}),
    ]
    summary = PlacementDriveAnalytics.summarize(items)
    assert summary["module"] == "placements"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 86
    assert isinstance(summary["status_breakdown"], dict)
    top = PlacementDriveAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PlacementDriveAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PlacementDriveAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_placements_exporters() -> None:
    items = [PlacementDrive(id=1, **{'name': 'Placements Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Placements.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Placements Record Alpha' in json_text
    assert "# Placements Export" in md_text
