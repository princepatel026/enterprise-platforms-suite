"""Analytics and exporter tests for Waste Bins."""
from __future__ import annotations

from app.analytics.metrics.waste_bins import WasteBinAnalytics
from app.domain.models.waste_bins import WasteBin
from app.infrastructure.exporters.waste_bins import export_csv, export_json, export_markdown


def test_waste_bins_analytics_summary_and_buckets() -> None:
    items = [
        WasteBin(id=1, **{'name': 'Waste Bins Record Alpha', 'category': 'sanitation', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Waste Bins.'}),
        WasteBin(id=2, **{'name': 'Waste Bins Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Waste Bins.'}),
    ]
    summary = WasteBinAnalytics.summarize(items)
    assert summary["module"] == "waste_bins"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 80
    assert isinstance(summary["status_breakdown"], dict)
    top = WasteBinAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WasteBinAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WasteBinAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_waste_bins_exporters() -> None:
    items = [WasteBin(id=1, **{'name': 'Waste Bins Record Alpha', 'category': 'sanitation', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Waste Bins.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Waste Bins Record Alpha' in json_text
    assert "# Waste Bins Export" in md_text
