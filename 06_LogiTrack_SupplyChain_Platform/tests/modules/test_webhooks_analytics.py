"""Analytics and exporter tests for Webhooks."""
from __future__ import annotations

from app.analytics.metrics.webhooks import TrackWebhookAnalytics
from app.domain.models.webhooks import TrackWebhook
from app.infrastructure.exporters.webhooks import export_csv, export_json, export_markdown


def test_webhooks_analytics_summary_and_buckets() -> None:
    items = [
        TrackWebhook(id=1, **{'name': 'Webhooks Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Webhooks.'}),
        TrackWebhook(id=2, **{'name': 'Webhooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Webhooks.'}),
    ]
    summary = TrackWebhookAnalytics.summarize(items)
    assert summary["module"] == "webhooks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 131
    assert isinstance(summary["status_breakdown"], dict)
    top = TrackWebhookAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TrackWebhookAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TrackWebhookAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_webhooks_exporters() -> None:
    items = [TrackWebhook(id=1, **{'name': 'Webhooks Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Webhooks.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Webhooks Record Alpha' in json_text
    assert "# Webhooks Export" in md_text
