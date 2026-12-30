"""Analytics and exporter tests for Field Crews."""
from __future__ import annotations

from app.analytics.metrics.maintenance import CrewWorkOrderAnalytics
from app.domain.models.maintenance import CrewWorkOrder
from app.infrastructure.exporters.maintenance import export_csv, export_json, export_markdown


def test_maintenance_analytics_summary_and_buckets() -> None:
    items = [
        CrewWorkOrder(id=1, **{'name': 'Field Crews Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Field Crews.'}),
        CrewWorkOrder(id=2, **{'name': 'Field Crews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Field Crews.'}),
    ]
    summary = CrewWorkOrderAnalytics.summarize(items)
    assert summary["module"] == "maintenance"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 110
    assert isinstance(summary["status_breakdown"], dict)
    top = CrewWorkOrderAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CrewWorkOrderAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CrewWorkOrderAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_maintenance_exporters() -> None:
    items = [CrewWorkOrder(id=1, **{'name': 'Field Crews Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Field Crews.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Field Crews Record Alpha' in json_text
    assert "# Field Crews Export" in md_text
