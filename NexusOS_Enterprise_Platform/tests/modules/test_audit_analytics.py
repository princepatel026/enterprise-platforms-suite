"""Analytics and exporter tests for Audit Trail."""
from __future__ import annotations

from app.analytics.metrics.audit import AuditEntryAnalytics
from app.domain.models.audit import AuditEntry
from app.infrastructure.exporters.audit import export_csv, export_json, export_markdown


def test_audit_analytics_summary_and_buckets() -> None:
    items = [
        AuditEntry(id=1, **{'name': 'habit.created', 'category': 'mutation', 'status': 'verified', 'latency_ms': 14, 'actor_id': 1, 'sla_ms': 200, 'priority': 2, 'notes': 'Created Morning Run'}),
        AuditEntry(id=2, **{'name': 'backup.exported', 'category': 'security', 'status': 'info', 'latency_ms': 88, 'actor_id': 1, 'sla_ms': 500, 'priority': 1, 'notes': 'Nightly archive'}),
    ]
    summary = AuditEntryAnalytics.summarize(items)
    assert summary["module"] == "audit"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 102
    assert isinstance(summary["status_breakdown"], dict)
    top = AuditEntryAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AuditEntryAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AuditEntryAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_audit_exporters() -> None:
    items = [AuditEntry(id=1, **{'name': 'habit.created', 'category': 'mutation', 'status': 'verified', 'latency_ms': 14, 'actor_id': 1, 'sla_ms': 200, 'priority': 2, 'notes': 'Created Morning Run'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'habit.created' in json_text
    assert "# Audit Trail Export" in md_text
