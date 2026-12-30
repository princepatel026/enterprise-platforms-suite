"""Analytics and exporter tests for Outages."""
from __future__ import annotations

from app.analytics.metrics.incidents import OutageRecordAnalytics
from app.domain.models.incidents import OutageRecord
from app.infrastructure.exporters.incidents import export_csv, export_json, export_markdown


def test_incidents_analytics_summary_and_buckets() -> None:
    items = [
        OutageRecord(id=1, **{'name': 'Outages Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Outages.'}),
        OutageRecord(id=2, **{'name': 'Outages Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Outages.'}),
    ]
    summary = OutageRecordAnalytics.summarize(items)
    assert summary["module"] == "incidents"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 83
    assert isinstance(summary["status_breakdown"], dict)
    top = OutageRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OutageRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OutageRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_incidents_exporters() -> None:
    items = [OutageRecord(id=1, **{'name': 'Outages Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Outages.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Outages Record Alpha' in json_text
    assert "# Outages Export" in md_text
