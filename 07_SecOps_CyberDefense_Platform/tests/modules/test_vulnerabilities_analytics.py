"""Analytics and exporter tests for Vulnerabilities."""
from __future__ import annotations

from app.analytics.metrics.vulnerabilities import CveRecordAnalytics
from app.domain.models.vulnerabilities import CveRecord
from app.infrastructure.exporters.vulnerabilities import export_csv, export_json, export_markdown


def test_vulnerabilities_analytics_summary_and_buckets() -> None:
    items = [
        CveRecord(id=1, **{'name': 'Vulnerabilities Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Vulnerabilities.'}),
        CveRecord(id=2, **{'name': 'Vulnerabilities Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Vulnerabilities.'}),
    ]
    summary = CveRecordAnalytics.summarize(items)
    assert summary["module"] == "vulnerabilities"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 26
    assert isinstance(summary["status_breakdown"], dict)
    top = CveRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CveRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CveRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_vulnerabilities_exporters() -> None:
    items = [CveRecord(id=1, **{'name': 'Vulnerabilities Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Vulnerabilities.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Vulnerabilities Record Alpha' in json_text
    assert "# Vulnerabilities Export" in md_text
