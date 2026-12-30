"""Analytics and exporter tests for Config Maps."""
from __future__ import annotations

from app.analytics.metrics.config_maps import ConfigEntryAnalytics
from app.domain.models.config_maps import ConfigEntry
from app.infrastructure.exporters.config_maps import export_csv, export_json, export_markdown


def test_config_maps_analytics_summary_and_buckets() -> None:
    items = [
        ConfigEntry(id=1, **{'name': 'Config Maps Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Config Maps.'}),
        ConfigEntry(id=2, **{'name': 'Config Maps Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Config Maps.'}),
    ]
    summary = ConfigEntryAnalytics.summarize(items)
    assert summary["module"] == "config_maps"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 53
    assert isinstance(summary["status_breakdown"], dict)
    top = ConfigEntryAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ConfigEntryAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ConfigEntryAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_config_maps_exporters() -> None:
    items = [ConfigEntry(id=1, **{'name': 'Config Maps Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Config Maps.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Config Maps Record Alpha' in json_text
    assert "# Config Maps Export" in md_text
