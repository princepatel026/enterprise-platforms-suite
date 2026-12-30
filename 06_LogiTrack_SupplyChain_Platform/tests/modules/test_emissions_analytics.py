"""Analytics and exporter tests for Carbon Footprint."""
from __future__ import annotations

from app.analytics.metrics.emissions import CarbonLogAnalytics
from app.domain.models.emissions import CarbonLog
from app.infrastructure.exporters.emissions import export_csv, export_json, export_markdown


def test_emissions_analytics_summary_and_buckets() -> None:
    items = [
        CarbonLog(id=1, **{'name': 'Carbon Footprint Record Alpha', 'category': 'sustainability', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Carbon Footprint.'}),
        CarbonLog(id=2, **{'name': 'Carbon Footprint Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Carbon Footprint.'}),
    ]
    summary = CarbonLogAnalytics.summarize(items)
    assert summary["module"] == "emissions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 116
    assert isinstance(summary["status_breakdown"], dict)
    top = CarbonLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CarbonLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CarbonLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_emissions_exporters() -> None:
    items = [CarbonLog(id=1, **{'name': 'Carbon Footprint Record Alpha', 'category': 'sustainability', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Carbon Footprint.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Carbon Footprint Record Alpha' in json_text
    assert "# Carbon Footprint Export" in md_text
