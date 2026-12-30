"""Analytics and exporter tests for Campus Events."""
from __future__ import annotations

from app.analytics.metrics.events import CampusEventAnalytics
from app.domain.models.events import CampusEvent
from app.infrastructure.exporters.events import export_csv, export_json, export_markdown


def test_events_analytics_summary_and_buckets() -> None:
    items = [
        CampusEvent(id=1, **{'name': 'Campus Events Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Campus Events.'}),
        CampusEvent(id=2, **{'name': 'Campus Events Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Campus Events.'}),
    ]
    summary = CampusEventAnalytics.summarize(items)
    assert summary["module"] == "events"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 83
    assert isinstance(summary["status_breakdown"], dict)
    top = CampusEventAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CampusEventAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CampusEventAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_events_exporters() -> None:
    items = [CampusEvent(id=1, **{'name': 'Campus Events Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Campus Events.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Campus Events Record Alpha' in json_text
    assert "# Campus Events Export" in md_text
