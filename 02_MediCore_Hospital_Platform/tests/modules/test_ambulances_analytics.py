"""Analytics and exporter tests for Ambulances."""
from __future__ import annotations

from app.analytics.metrics.ambulances import AmbulanceUnitAnalytics
from app.domain.models.ambulances import AmbulanceUnit
from app.infrastructure.exporters.ambulances import export_csv, export_json, export_markdown


def test_ambulances_analytics_summary_and_buckets() -> None:
    items = [
        AmbulanceUnit(id=1, **{'name': 'Ambulances Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Ambulances.'}),
        AmbulanceUnit(id=2, **{'name': 'Ambulances Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Ambulances.'}),
    ]
    summary = AmbulanceUnitAnalytics.summarize(items)
    assert summary["module"] == "ambulances"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 74
    assert isinstance(summary["status_breakdown"], dict)
    top = AmbulanceUnitAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AmbulanceUnitAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AmbulanceUnitAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_ambulances_exporters() -> None:
    items = [AmbulanceUnit(id=1, **{'name': 'Ambulances Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Ambulances.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Ambulances Record Alpha' in json_text
    assert "# Ambulances Export" in md_text
