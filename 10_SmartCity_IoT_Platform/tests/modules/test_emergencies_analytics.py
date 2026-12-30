"""Analytics and exporter tests for Emergencies."""
from __future__ import annotations

from app.analytics.metrics.emergencies import CityEmergencyAnalytics
from app.domain.models.emergencies import CityEmergency
from app.infrastructure.exporters.emergencies import export_csv, export_json, export_markdown


def test_emergencies_analytics_summary_and_buckets() -> None:
    items = [
        CityEmergency(id=1, **{'name': 'Emergencies Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Emergencies.'}),
        CityEmergency(id=2, **{'name': 'Emergencies Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Emergencies.'}),
    ]
    summary = CityEmergencyAnalytics.summarize(items)
    assert summary["module"] == "emergencies"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 89
    assert isinstance(summary["status_breakdown"], dict)
    top = CityEmergencyAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CityEmergencyAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CityEmergencyAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_emergencies_exporters() -> None:
    items = [CityEmergency(id=1, **{'name': 'Emergencies Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Emergencies.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Emergencies Record Alpha' in json_text
    assert "# Emergencies Export" in md_text
