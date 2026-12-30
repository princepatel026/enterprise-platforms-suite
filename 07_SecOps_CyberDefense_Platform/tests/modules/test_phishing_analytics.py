"""Analytics and exporter tests for Phishing Reports."""
from __future__ import annotations

from app.analytics.metrics.phishing import PhishReportAnalytics
from app.domain.models.phishing import PhishReport
from app.infrastructure.exporters.phishing import export_csv, export_json, export_markdown


def test_phishing_analytics_summary_and_buckets() -> None:
    items = [
        PhishReport(id=1, **{'name': 'Phishing Reports Record Alpha', 'category': 'awareness', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Phishing Reports.'}),
        PhishReport(id=2, **{'name': 'Phishing Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Phishing Reports.'}),
    ]
    summary = PhishReportAnalytics.summarize(items)
    assert summary["module"] == "phishing"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 89
    assert isinstance(summary["status_breakdown"], dict)
    top = PhishReportAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PhishReportAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PhishReportAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_phishing_exporters() -> None:
    items = [PhishReport(id=1, **{'name': 'Phishing Reports Record Alpha', 'category': 'awareness', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Phishing Reports.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Phishing Reports Record Alpha' in json_text
    assert "# Phishing Reports Export" in md_text
