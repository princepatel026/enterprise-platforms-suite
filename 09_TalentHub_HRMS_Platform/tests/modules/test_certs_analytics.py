"""Analytics and exporter tests for Certifications."""
from __future__ import annotations

from app.analytics.metrics.certs import StaffCertAnalytics
from app.domain.models.certs import StaffCert
from app.infrastructure.exporters.certs import export_csv, export_json, export_markdown


def test_certs_analytics_summary_and_buckets() -> None:
    items = [
        StaffCert(id=1, **{'name': 'Certifications Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Certifications.'}),
        StaffCert(id=2, **{'name': 'Certifications Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Certifications.'}),
    ]
    summary = StaffCertAnalytics.summarize(items)
    assert summary["module"] == "certs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 104
    assert isinstance(summary["status_breakdown"], dict)
    top = StaffCertAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = StaffCertAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = StaffCertAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_certs_exporters() -> None:
    items = [StaffCert(id=1, **{'name': 'Certifications Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Certifications.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Certifications Record Alpha' in json_text
    assert "# Certifications Export" in md_text
