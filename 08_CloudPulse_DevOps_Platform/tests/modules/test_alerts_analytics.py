"""Analytics and exporter tests for Alerts."""
from __future__ import annotations

from app.analytics.metrics.alerts import PagerAlertAnalytics
from app.domain.models.alerts import PagerAlert
from app.infrastructure.exporters.alerts import export_csv, export_json, export_markdown


def test_alerts_analytics_summary_and_buckets() -> None:
    items = [
        PagerAlert(id=1, **{'name': 'Alerts Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Alerts.'}),
        PagerAlert(id=2, **{'name': 'Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Alerts.'}),
    ]
    summary = PagerAlertAnalytics.summarize(items)
    assert summary["module"] == "alerts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 80
    assert isinstance(summary["status_breakdown"], dict)
    top = PagerAlertAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PagerAlertAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PagerAlertAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_alerts_exporters() -> None:
    items = [PagerAlert(id=1, **{'name': 'Alerts Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Alerts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Alerts Record Alpha' in json_text
    assert "# Alerts Export" in md_text
