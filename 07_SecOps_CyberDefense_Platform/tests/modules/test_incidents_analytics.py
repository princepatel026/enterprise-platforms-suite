"""Analytics and exporter tests for Incidents."""
from __future__ import annotations

from app.analytics.metrics.incidents import SecIncidentAnalytics
from app.domain.models.incidents import SecIncident
from app.infrastructure.exporters.incidents import export_csv, export_json, export_markdown


def test_incidents_analytics_summary_and_buckets() -> None:
    items = [
        SecIncident(id=1, **{'name': 'Incidents Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Incidents.'}),
        SecIncident(id=2, **{'name': 'Incidents Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Incidents.'}),
    ]
    summary = SecIncidentAnalytics.summarize(items)
    assert summary["module"] == "incidents"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 23
    assert isinstance(summary["status_breakdown"], dict)
    top = SecIncidentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SecIncidentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SecIncidentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_incidents_exporters() -> None:
    items = [SecIncident(id=1, **{'name': 'Incidents Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Incidents.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Incidents Record Alpha' in json_text
    assert "# Incidents Export" in md_text
