"""Analytics and exporter tests for AML Alerts."""
from __future__ import annotations

from app.analytics.metrics.aml_alerts import AmlAlertAnalytics
from app.domain.models.aml_alerts import AmlAlert
from app.infrastructure.exporters.aml_alerts import export_csv, export_json, export_markdown


def test_aml_alerts_analytics_summary_and_buckets() -> None:
    items = [
        AmlAlert(id=1, **{'name': 'AML Alerts Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for AML Alerts.'}),
        AmlAlert(id=2, **{'name': 'AML Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for AML Alerts.'}),
    ]
    summary = AmlAlertAnalytics.summarize(items)
    assert summary["module"] == "aml_alerts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 62
    assert isinstance(summary["status_breakdown"], dict)
    top = AmlAlertAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AmlAlertAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AmlAlertAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_aml_alerts_exporters() -> None:
    items = [AmlAlert(id=1, **{'name': 'AML Alerts Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for AML Alerts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'AML Alerts Record Alpha' in json_text
    assert "# AML Alerts Export" in md_text
