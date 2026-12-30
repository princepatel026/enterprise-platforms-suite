"""Analytics and exporter tests for Solar Arrays."""
from __future__ import annotations

from app.analytics.metrics.solar_farms import SolarArrayAnalytics
from app.domain.models.solar_farms import SolarArray
from app.infrastructure.exporters.solar_farms import export_csv, export_json, export_markdown


def test_solar_farms_analytics_summary_and_buckets() -> None:
    items = [
        SolarArray(id=1, **{'name': 'Solar Arrays Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Solar Arrays.'}),
        SolarArray(id=2, **{'name': 'Solar Arrays Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Solar Arrays.'}),
    ]
    summary = SolarArrayAnalytics.summarize(items)
    assert summary["module"] == "solar_farms"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 74
    assert isinstance(summary["status_breakdown"], dict)
    top = SolarArrayAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SolarArrayAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SolarArrayAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_solar_farms_exporters() -> None:
    items = [SolarArray(id=1, **{'name': 'Solar Arrays Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Solar Arrays.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Solar Arrays Record Alpha' in json_text
    assert "# Solar Arrays Export" in md_text
