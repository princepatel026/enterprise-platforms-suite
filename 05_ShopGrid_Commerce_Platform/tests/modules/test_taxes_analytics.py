"""Analytics and exporter tests for Tax Regions."""
from __future__ import annotations

from app.analytics.metrics.taxes import TaxRegionAnalytics
from app.domain.models.taxes import TaxRegion
from app.infrastructure.exporters.taxes import export_csv, export_json, export_markdown


def test_taxes_analytics_summary_and_buckets() -> None:
    items = [
        TaxRegion(id=1, **{'name': 'Tax Regions Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Tax Regions.'}),
        TaxRegion(id=2, **{'name': 'Tax Regions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Tax Regions.'}),
    ]
    summary = TaxRegionAnalytics.summarize(items)
    assert summary["module"] == "taxes"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 107
    assert isinstance(summary["status_breakdown"], dict)
    top = TaxRegionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TaxRegionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TaxRegionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_taxes_exporters() -> None:
    items = [TaxRegion(id=1, **{'name': 'Tax Regions Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Tax Regions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Tax Regions Record Alpha' in json_text
    assert "# Tax Regions Export" in md_text
