"""Analytics and exporter tests for TLS Certificates."""
from __future__ import annotations

from app.analytics.metrics.certificates import TlsCertRecordAnalytics
from app.domain.models.certificates import TlsCertRecord
from app.infrastructure.exporters.certificates import export_csv, export_json, export_markdown


def test_certificates_analytics_summary_and_buckets() -> None:
    items = [
        TlsCertRecord(id=1, **{'name': 'TLS Certificates Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for TLS Certificates.'}),
        TlsCertRecord(id=2, **{'name': 'TLS Certificates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for TLS Certificates.'}),
    ]
    summary = TlsCertRecordAnalytics.summarize(items)
    assert summary["module"] == "certificates"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 83
    assert isinstance(summary["status_breakdown"], dict)
    top = TlsCertRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TlsCertRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TlsCertRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_certificates_exporters() -> None:
    items = [TlsCertRecord(id=1, **{'name': 'TLS Certificates Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for TLS Certificates.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'TLS Certificates Record Alpha' in json_text
    assert "# TLS Certificates Export" in md_text
