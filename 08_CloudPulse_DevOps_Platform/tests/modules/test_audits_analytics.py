"""Analytics and exporter tests for Audit Trail."""
from __future__ import annotations

from app.analytics.metrics.audits import DeployAuditAnalytics
from app.domain.models.audits import DeployAudit
from app.infrastructure.exporters.audits import export_csv, export_json, export_markdown


def test_audits_analytics_summary_and_buckets() -> None:
    items = [
        DeployAudit(id=1, **{'name': 'Audit Trail Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Audit Trail.'}),
        DeployAudit(id=2, **{'name': 'Audit Trail Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Audit Trail.'}),
    ]
    summary = DeployAuditAnalytics.summarize(items)
    assert summary["module"] == "audits"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 131
    assert isinstance(summary["status_breakdown"], dict)
    top = DeployAuditAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DeployAuditAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DeployAuditAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_audits_exporters() -> None:
    items = [DeployAudit(id=1, **{'name': 'Audit Trail Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Audit Trail.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Audit Trail Record Alpha' in json_text
    assert "# Audit Trail Export" in md_text
