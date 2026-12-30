"""Analytics and exporter tests for Ops Alerts."""
from __future__ import annotations

from app.analytics.metrics.alerts import OpsAlertAnalytics
from app.domain.models.alerts import OpsAlert
from app.infrastructure.exporters.alerts import export_csv, export_json, export_markdown


def test_alerts_analytics_summary_and_buckets() -> None:
    items = [
        OpsAlert(id=1, **{'name': 'Ops Alerts Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Ops Alerts.'}),
        OpsAlert(id=2, **{'name': 'Ops Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Ops Alerts.'}),
    ]
    summary = OpsAlertAnalytics.summarize(items)
    assert summary["module"] == "alerts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 128
    assert isinstance(summary["status_breakdown"], dict)
    top = OpsAlertAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OpsAlertAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OpsAlertAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_alerts_exporters() -> None:
    items = [OpsAlert(id=1, **{'name': 'Ops Alerts Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Ops Alerts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Ops Alerts Record Alpha' in json_text
    assert "# Ops Alerts Export" in md_text
