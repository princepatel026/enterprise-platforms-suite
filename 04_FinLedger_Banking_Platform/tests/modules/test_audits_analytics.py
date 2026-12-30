"""Analytics and exporter tests for Audit Logs."""
from __future__ import annotations

from app.analytics.metrics.audits import FinAuditLogAnalytics
from app.domain.models.audits import FinAuditLog
from app.infrastructure.exporters.audits import export_csv, export_json, export_markdown


def test_audits_analytics_summary_and_buckets() -> None:
    items = [
        FinAuditLog(id=1, **{'name': 'Audit Logs Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Audit Logs.'}),
        FinAuditLog(id=2, **{'name': 'Audit Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Audit Logs.'}),
    ]
    summary = FinAuditLogAnalytics.summarize(items)
    assert summary["module"] == "audits"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 125
    assert isinstance(summary["status_breakdown"], dict)
    top = FinAuditLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FinAuditLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FinAuditLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_audits_exporters() -> None:
    items = [FinAuditLog(id=1, **{'name': 'Audit Logs Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Audit Logs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Audit Logs Record Alpha' in json_text
    assert "# Audit Logs Export" in md_text
