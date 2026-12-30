"""Analytics and exporter tests for DNS Auditing."""
from __future__ import annotations

from app.analytics.metrics.dns_records import DnsAuditItemAnalytics
from app.domain.models.dns_records import DnsAuditItem
from app.infrastructure.exporters.dns_records import export_csv, export_json, export_markdown


def test_dns_records_analytics_summary_and_buckets() -> None:
    items = [
        DnsAuditItem(id=1, **{'name': 'DNS Auditing Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for DNS Auditing.'}),
        DnsAuditItem(id=2, **{'name': 'DNS Auditing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for DNS Auditing.'}),
    ]
    summary = DnsAuditItemAnalytics.summarize(items)
    assert summary["module"] == "dns_records"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 86
    assert isinstance(summary["status_breakdown"], dict)
    top = DnsAuditItemAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DnsAuditItemAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DnsAuditItemAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_dns_records_exporters() -> None:
    items = [DnsAuditItem(id=1, **{'name': 'DNS Auditing Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for DNS Auditing.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'DNS Auditing Record Alpha' in json_text
    assert "# DNS Auditing Export" in md_text
