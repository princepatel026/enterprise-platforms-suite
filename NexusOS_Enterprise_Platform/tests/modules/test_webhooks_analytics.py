"""Analytics and exporter tests for Webhook Manager."""
from __future__ import annotations

from app.analytics.metrics.webhooks import WebhookSubAnalytics
from app.domain.models.webhooks import WebhookSub
from app.infrastructure.exporters.webhooks import export_csv, export_json, export_markdown


def test_webhooks_analytics_summary_and_buckets() -> None:
    items = [
        WebhookSub(id=1, **{'name': 'Slack Alerts Hook', 'category': 'alerts', 'status': 'active', 'deliveries': 120, 'failures': 1, 'max_retries': 5, 'priority': 1, 'notes': 'https://hooks.example.com/a'}),
        WebhookSub(id=2, **{'name': 'Analytics Sink', 'category': 'metrics', 'status': 'paused', 'deliveries': 45, 'failures': 4, 'max_retries': 3, 'priority': 3, 'notes': 'https://sink.example.com/b'}),
    ]
    summary = WebhookSubAnalytics.summarize(items)
    assert summary["module"] == "webhooks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 165
    assert isinstance(summary["status_breakdown"], dict)
    top = WebhookSubAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WebhookSubAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WebhookSubAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_webhooks_exporters() -> None:
    items = [WebhookSub(id=1, **{'name': 'Slack Alerts Hook', 'category': 'alerts', 'status': 'active', 'deliveries': 120, 'failures': 1, 'max_retries': 5, 'priority': 1, 'notes': 'https://hooks.example.com/a'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Slack Alerts Hook' in json_text
    assert "# Webhook Manager Export" in md_text
