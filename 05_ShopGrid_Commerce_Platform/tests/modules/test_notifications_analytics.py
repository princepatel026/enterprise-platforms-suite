"""Analytics and exporter tests for Alerts."""
from __future__ import annotations

from app.analytics.metrics.notifications import ShopAlertAnalytics
from app.domain.models.notifications import ShopAlert
from app.infrastructure.exporters.notifications import export_csv, export_json, export_markdown


def test_notifications_analytics_summary_and_buckets() -> None:
    items = [
        ShopAlert(id=1, **{'name': 'Alerts Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Alerts.'}),
        ShopAlert(id=2, **{'name': 'Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Alerts.'}),
    ]
    summary = ShopAlertAnalytics.summarize(items)
    assert summary["module"] == "notifications"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 128
    assert isinstance(summary["status_breakdown"], dict)
    top = ShopAlertAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ShopAlertAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ShopAlertAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_notifications_exporters() -> None:
    items = [ShopAlert(id=1, **{'name': 'Alerts Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Alerts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Alerts Record Alpha' in json_text
    assert "# Alerts Export" in md_text
