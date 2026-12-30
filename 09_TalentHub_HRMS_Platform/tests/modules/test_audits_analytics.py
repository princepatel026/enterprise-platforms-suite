"""Analytics and exporter tests for Audit Logs."""
from __future__ import annotations

from app.analytics.metrics.audits import HrAuditLogAnalytics
from app.domain.models.audits import HrAuditLog
from app.infrastructure.exporters.audits import export_csv, export_json, export_markdown


def test_audits_analytics_summary_and_buckets() -> None:
    items = [
        HrAuditLog(id=1, **{'name': 'Audit Logs Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Audit Logs.'}),
        HrAuditLog(id=2, **{'name': 'Audit Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Audit Logs.'}),
    ]
    summary = HrAuditLogAnalytics.summarize(items)
    assert summary["module"] == "audits"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 131
    assert isinstance(summary["status_breakdown"], dict)
    top = HrAuditLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HrAuditLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HrAuditLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_audits_exporters() -> None:
    items = [HrAuditLog(id=1, **{'name': 'Audit Logs Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Audit Logs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Audit Logs Record Alpha' in json_text
    assert "# Audit Logs Export" in md_text
