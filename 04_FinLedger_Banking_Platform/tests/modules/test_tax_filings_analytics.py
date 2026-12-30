"""Analytics and exporter tests for Tax Filings."""
from __future__ import annotations

from app.analytics.metrics.tax_filings import TaxFilingAnalytics
from app.domain.models.tax_filings import TaxFiling
from app.infrastructure.exporters.tax_filings import export_csv, export_json, export_markdown


def test_tax_filings_analytics_summary_and_buckets() -> None:
    items = [
        TaxFiling(id=1, **{'name': 'Tax Filings Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Tax Filings.'}),
        TaxFiling(id=2, **{'name': 'Tax Filings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Tax Filings.'}),
    ]
    summary = TaxFilingAnalytics.summarize(items)
    assert summary["module"] == "tax_filings"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 77
    assert isinstance(summary["status_breakdown"], dict)
    top = TaxFilingAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TaxFilingAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TaxFilingAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_tax_filings_exporters() -> None:
    items = [TaxFiling(id=1, **{'name': 'Tax Filings Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Tax Filings.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Tax Filings Record Alpha' in json_text
    assert "# Tax Filings Export" in md_text
