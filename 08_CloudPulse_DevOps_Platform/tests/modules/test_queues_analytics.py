"""Analytics and exporter tests for Message Queues."""
from __future__ import annotations

from app.analytics.metrics.queues import MessageQueueAnalytics
from app.domain.models.queues import MessageQueue
from app.infrastructure.exporters.queues import export_csv, export_json, export_markdown


def test_queues_analytics_summary_and_buckets() -> None:
    items = [
        MessageQueue(id=1, **{'name': 'Message Queues Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Message Queues.'}),
        MessageQueue(id=2, **{'name': 'Message Queues Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Message Queues.'}),
    ]
    summary = MessageQueueAnalytics.summarize(items)
    assert summary["module"] == "queues"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 68
    assert isinstance(summary["status_breakdown"], dict)
    top = MessageQueueAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = MessageQueueAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = MessageQueueAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_queues_exporters() -> None:
    items = [MessageQueue(id=1, **{'name': 'Message Queues Record Alpha', 'category': 'data', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Message Queues.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Message Queues Record Alpha' in json_text
    assert "# Message Queues Export" in md_text
