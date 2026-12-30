"""Analytics and exporter tests for Smart Buildings."""
from __future__ import annotations

from app.analytics.metrics.buildings import SmartBuildingAnalytics
from app.domain.models.buildings import SmartBuilding
from app.infrastructure.exporters.buildings import export_csv, export_json, export_markdown


def test_buildings_analytics_summary_and_buckets() -> None:
    items = [
        SmartBuilding(id=1, **{'name': 'Smart Buildings Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Smart Buildings.'}),
        SmartBuilding(id=2, **{'name': 'Smart Buildings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Smart Buildings.'}),
    ]
    summary = SmartBuildingAnalytics.summarize(items)
    assert summary["module"] == "buildings"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 125
    assert isinstance(summary["status_breakdown"], dict)
    top = SmartBuildingAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SmartBuildingAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SmartBuildingAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_buildings_exporters() -> None:
    items = [SmartBuilding(id=1, **{'name': 'Smart Buildings Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Smart Buildings.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Smart Buildings Record Alpha' in json_text
    assert "# Smart Buildings Export" in md_text
