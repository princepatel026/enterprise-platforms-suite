"""Analytics and exporter tests for Incident Response Log."""
from __future__ import annotations

from app.analytics.metrics.incidents import IncidentRecordAnalytics
from app.domain.models.incidents import IncidentRecord
from app.infrastructure.exporters.incidents import export_csv, export_json, export_markdown


def test_incidents_analytics_summary_and_buckets() -> None:
    items = [
        IncidentRecord(id=1, **{'name': 'High Read Latency Spike', 'category': 'database', 'status': 'resolved', 'mttr_minutes': 28, 'affected_users': 12, 'sla_minutes': 60, 'priority': 1, 'notes': 'Added missing index'}),
        IncidentRecord(id=2, **{'name': 'Webhook Retry Backlog', 'category': 'integrations', 'status': 'mitigated', 'mttr_minutes': 41, 'affected_users': 3, 'sla_minutes': 90, 'priority': 2, 'notes': 'Drained queue'}),
    ]
    summary = IncidentRecordAnalytics.summarize(items)
    assert summary["module"] == "incidents"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 69
    assert isinstance(summary["status_breakdown"], dict)
    top = IncidentRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = IncidentRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = IncidentRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_incidents_exporters() -> None:
    items = [IncidentRecord(id=1, **{'name': 'High Read Latency Spike', 'category': 'database', 'status': 'resolved', 'mttr_minutes': 28, 'affected_users': 12, 'sla_minutes': 60, 'priority': 1, 'notes': 'Added missing index'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'High Read Latency Spike' in json_text
    assert "# Incident Response Log Export" in md_text
