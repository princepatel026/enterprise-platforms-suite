"""Analytics and exporter tests for Safety Incidents."""
from __future__ import annotations

from app.analytics.metrics.incidents import SafetyIncidentAnalytics
from app.domain.models.incidents import SafetyIncident
from app.infrastructure.exporters.incidents import export_csv, export_json, export_markdown


def test_incidents_analytics_summary_and_buckets() -> None:
    items = [
        SafetyIncident(id=1, **{'name': 'Safety Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Safety Incidents.'}),
        SafetyIncident(id=2, **{'name': 'Safety Incidents Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Safety Incidents.'}),
    ]
    summary = SafetyIncidentAnalytics.summarize(items)
    assert summary["module"] == "incidents"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 122
    assert isinstance(summary["status_breakdown"], dict)
    top = SafetyIncidentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SafetyIncidentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SafetyIncidentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_incidents_exporters() -> None:
    items = [SafetyIncident(id=1, **{'name': 'Safety Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Safety Incidents.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Safety Incidents Record Alpha' in json_text
    assert "# Safety Incidents Export" in md_text
