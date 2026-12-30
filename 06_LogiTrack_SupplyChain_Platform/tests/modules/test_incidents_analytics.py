"""Analytics and exporter tests for Incidents."""
from __future__ import annotations

from app.analytics.metrics.incidents import TransitIncidentAnalytics
from app.domain.models.incidents import TransitIncident
from app.infrastructure.exporters.incidents import export_csv, export_json, export_markdown


def test_incidents_analytics_summary_and_buckets() -> None:
    items = [
        TransitIncident(id=1, **{'name': 'Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Incidents.'}),
        TransitIncident(id=2, **{'name': 'Incidents Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Incidents.'}),
    ]
    summary = TransitIncidentAnalytics.summarize(items)
    assert summary["module"] == "incidents"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 95
    assert isinstance(summary["status_breakdown"], dict)
    top = TransitIncidentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TransitIncidentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TransitIncidentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_incidents_exporters() -> None:
    items = [TransitIncident(id=1, **{'name': 'Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Incidents.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Incidents Record Alpha' in json_text
    assert "# Incidents Export" in md_text
