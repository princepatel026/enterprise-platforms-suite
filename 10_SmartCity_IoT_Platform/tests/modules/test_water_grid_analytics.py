"""Analytics and exporter tests for Water Grid."""
from __future__ import annotations

from app.analytics.metrics.water_grid import WaterMeterAnalytics
from app.domain.models.water_grid import WaterMeter
from app.infrastructure.exporters.water_grid import export_csv, export_json, export_markdown


def test_water_grid_analytics_summary_and_buckets() -> None:
    items = [
        WaterMeter(id=1, **{'name': 'Water Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Water Grid.'}),
        WaterMeter(id=2, **{'name': 'Water Grid Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Water Grid.'}),
    ]
    summary = WaterMeterAnalytics.summarize(items)
    assert summary["module"] == "water_grid"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 65
    assert isinstance(summary["status_breakdown"], dict)
    top = WaterMeterAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WaterMeterAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WaterMeterAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_water_grid_exporters() -> None:
    items = [WaterMeter(id=1, **{'name': 'Water Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Water Grid.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Water Grid Record Alpha' in json_text
    assert "# Water Grid Export" in md_text
