"""Analytics and exporter tests for Certificates."""
from __future__ import annotations

from app.analytics.metrics.certificates import CertificateAnalytics
from app.domain.models.certificates import Certificate
from app.infrastructure.exporters.certificates import export_csv, export_json, export_markdown


def test_certificates_analytics_summary_and_buckets() -> None:
    items = [
        Certificate(id=1, **{'name': 'Certificates Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Certificates.'}),
        Certificate(id=2, **{'name': 'Certificates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Certificates.'}),
    ]
    summary = CertificateAnalytics.summarize(items)
    assert summary["module"] == "certificates"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 119
    assert isinstance(summary["status_breakdown"], dict)
    top = CertificateAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CertificateAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CertificateAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_certificates_exporters() -> None:
    items = [Certificate(id=1, **{'name': 'Certificates Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Certificates.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Certificates Record Alpha' in json_text
    assert "# Certificates Export" in md_text
