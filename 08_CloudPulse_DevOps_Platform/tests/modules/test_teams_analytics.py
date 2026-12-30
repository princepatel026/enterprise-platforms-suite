"""Analytics and exporter tests for Service Teams."""
from __future__ import annotations

from app.analytics.metrics.teams import ServiceOwnerAnalytics
from app.domain.models.teams import ServiceOwner
from app.infrastructure.exporters.teams import export_csv, export_json, export_markdown


def test_teams_analytics_summary_and_buckets() -> None:
    items = [
        ServiceOwner(id=1, **{'name': 'Service Teams Record Alpha', 'category': 'org', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Service Teams.'}),
        ServiceOwner(id=2, **{'name': 'Service Teams Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Service Teams.'}),
    ]
    summary = ServiceOwnerAnalytics.summarize(items)
    assert summary["module"] == "teams"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 128
    assert isinstance(summary["status_breakdown"], dict)
    top = ServiceOwnerAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ServiceOwnerAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ServiceOwnerAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_teams_exporters() -> None:
    items = [ServiceOwner(id=1, **{'name': 'Service Teams Record Alpha', 'category': 'org', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Service Teams.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Service Teams Record Alpha' in json_text
    assert "# Service Teams Export" in md_text
