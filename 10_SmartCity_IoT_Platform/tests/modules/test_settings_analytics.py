"""Analytics and exporter tests for City Config."""
from __future__ import annotations

from app.analytics.metrics.settings import CitySettingAnalytics
from app.domain.models.settings import CitySetting
from app.infrastructure.exporters.settings import export_csv, export_json, export_markdown


def test_settings_analytics_summary_and_buckets() -> None:
    items = [
        CitySetting(id=1, **{'name': 'City Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for City Config.'}),
        CitySetting(id=2, **{'name': 'City Config Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 44, 'secondary_value': 4, 'target_value': 54, 'priority': 2, 'notes': 'Secondary baseline record for City Config.'}),
    ]
    summary = CitySettingAnalytics.summarize(items)
    assert summary["module"] == "settings"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 137
    assert isinstance(summary["status_breakdown"], dict)
    top = CitySettingAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CitySettingAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CitySettingAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_settings_exporters() -> None:
    items = [CitySetting(id=1, **{'name': 'City Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for City Config.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'City Config Record Alpha' in json_text
    assert "# City Config Export" in md_text
