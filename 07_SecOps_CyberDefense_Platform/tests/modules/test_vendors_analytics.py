"""Analytics and exporter tests for Vendor Risk."""
from __future__ import annotations

from app.analytics.metrics.vendors import VendorRiskAnalytics
from app.domain.models.vendors import VendorRisk
from app.infrastructure.exporters.vendors import export_csv, export_json, export_markdown


def test_vendors_analytics_summary_and_buckets() -> None:
    items = [
        VendorRisk(id=1, **{'name': 'Vendor Risk Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Vendor Risk.'}),
        VendorRisk(id=2, **{'name': 'Vendor Risk Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Vendor Risk.'}),
    ]
    summary = VendorRiskAnalytics.summarize(items)
    assert summary["module"] == "vendors"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 131
    assert isinstance(summary["status_breakdown"], dict)
    top = VendorRiskAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = VendorRiskAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = VendorRiskAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_vendors_exporters() -> None:
    items = [VendorRisk(id=1, **{'name': 'Vendor Risk Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Vendor Risk.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Vendor Risk Record Alpha' in json_text
    assert "# Vendor Risk Export" in md_text
