"""Analytics and exporter tests for Pharmacy Stock."""
from __future__ import annotations

from app.analytics.metrics.pharmacy_stock import PharmacyItemAnalytics
from app.domain.models.pharmacy_stock import PharmacyItem
from app.infrastructure.exporters.pharmacy_stock import export_csv, export_json, export_markdown


def test_pharmacy_stock_analytics_summary_and_buckets() -> None:
    items = [
        PharmacyItem(id=1, **{'name': 'Pharmacy Stock Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Pharmacy Stock.'}),
        PharmacyItem(id=2, **{'name': 'Pharmacy Stock Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Pharmacy Stock.'}),
    ]
    summary = PharmacyItemAnalytics.summarize(items)
    assert summary["module"] == "pharmacy_stock"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 47
    assert isinstance(summary["status_breakdown"], dict)
    top = PharmacyItemAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PharmacyItemAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PharmacyItemAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_pharmacy_stock_exporters() -> None:
    items = [PharmacyItem(id=1, **{'name': 'Pharmacy Stock Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Pharmacy Stock.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Pharmacy Stock Record Alpha' in json_text
    assert "# Pharmacy Stock Export" in md_text
