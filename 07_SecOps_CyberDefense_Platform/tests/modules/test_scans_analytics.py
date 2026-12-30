"""Analytics and exporter tests for Authorized Scans."""
from __future__ import annotations

from app.analytics.metrics.scans import AuthorizedScanAnalytics
from app.domain.models.scans import AuthorizedScan
from app.infrastructure.exporters.scans import export_csv, export_json, export_markdown


def test_scans_analytics_summary_and_buckets() -> None:
    items = [
        AuthorizedScan(id=1, **{'name': 'Authorized Scans Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Authorized Scans.'}),
        AuthorizedScan(id=2, **{'name': 'Authorized Scans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Authorized Scans.'}),
    ]
    summary = AuthorizedScanAnalytics.summarize(items)
    assert summary["module"] == "scans"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 65
    assert isinstance(summary["status_breakdown"], dict)
    top = AuthorizedScanAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AuthorizedScanAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AuthorizedScanAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_scans_exporters() -> None:
    items = [AuthorizedScan(id=1, **{'name': 'Authorized Scans Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Authorized Scans.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Authorized Scans Record Alpha' in json_text
    assert "# Authorized Scans Export" in md_text
