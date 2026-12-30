"""Analytics and exporter tests for Controls."""
from __future__ import annotations

from app.analytics.metrics.controls import ComplianceCtrlAnalytics
from app.domain.models.controls import ComplianceCtrl
from app.infrastructure.exporters.controls import export_csv, export_json, export_markdown


def test_controls_analytics_summary_and_buckets() -> None:
    items = [
        ComplianceCtrl(id=1, **{'name': 'Controls Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Controls.'}),
        ComplianceCtrl(id=2, **{'name': 'Controls Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Controls.'}),
    ]
    summary = ComplianceCtrlAnalytics.summarize(items)
    assert summary["module"] == "controls"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 98
    assert isinstance(summary["status_breakdown"], dict)
    top = ComplianceCtrlAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ComplianceCtrlAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ComplianceCtrlAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_controls_exporters() -> None:
    items = [ComplianceCtrl(id=1, **{'name': 'Controls Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Controls.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Controls Record Alpha' in json_text
    assert "# Controls Export" in md_text
