"""Analytics and exporter tests for Webhooks."""
from __future__ import annotations

from app.analytics.metrics.webhooks import CityWebhookAnalytics
from app.domain.models.webhooks import CityWebhook
from app.infrastructure.exporters.webhooks import export_csv, export_json, export_markdown


def test_webhooks_analytics_summary_and_buckets() -> None:
    items = [
        CityWebhook(id=1, **{'name': 'Webhooks Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Webhooks.'}),
        CityWebhook(id=2, **{'name': 'Webhooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Webhooks.'}),
    ]
    summary = CityWebhookAnalytics.summarize(items)
    assert summary["module"] == "webhooks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 128
    assert isinstance(summary["status_breakdown"], dict)
    top = CityWebhookAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CityWebhookAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CityWebhookAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_webhooks_exporters() -> None:
    items = [CityWebhook(id=1, **{'name': 'Webhooks Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Webhooks.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Webhooks Record Alpha' in json_text
    assert "# Webhooks Export" in md_text
