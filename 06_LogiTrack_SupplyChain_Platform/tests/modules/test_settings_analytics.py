"""Analytics and exporter tests for Platform Config."""
from __future__ import annotations

from app.analytics.metrics.settings import LogiSettingAnalytics
from app.domain.models.settings import LogiSetting
from app.infrastructure.exporters.settings import export_csv, export_json, export_markdown


def test_settings_analytics_summary_and_buckets() -> None:
    items = [
        LogiSetting(id=1, **{'name': 'Platform Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for Platform Config.'}),
        LogiSetting(id=2, **{'name': 'Platform Config Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 44, 'secondary_value': 4, 'target_value': 54, 'priority': 2, 'notes': 'Secondary baseline record for Platform Config.'}),
    ]
    summary = LogiSettingAnalytics.summarize(items)
    assert summary["module"] == "settings"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 137
    assert isinstance(summary["status_breakdown"], dict)
    top = LogiSettingAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LogiSettingAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LogiSettingAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_settings_exporters() -> None:
    items = [LogiSetting(id=1, **{'name': 'Platform Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for Platform Config.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Platform Config Record Alpha' in json_text
    assert "# Platform Config Export" in md_text
