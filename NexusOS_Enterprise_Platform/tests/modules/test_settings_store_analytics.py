"""Analytics and exporter tests for Workspace Settings."""
from __future__ import annotations

from app.analytics.metrics.settings_store import WorkspaceSettingAnalytics
from app.domain.models.settings_store import WorkspaceSetting
from app.infrastructure.exporters.settings_store import export_csv, export_json, export_markdown


def test_settings_store_analytics_summary_and_buckets() -> None:
    items = [
        WorkspaceSetting(id=1, **{'name': 'feature.dark_mode', 'category': 'ui', 'status': 'enabled', 'version_num': 2, 'change_count': 3, 'rollout_pct': 100, 'priority': 2, 'notes': 'Default enabled'}),
        WorkspaceSetting(id=2, **{'name': 'feature.ai_assistant', 'category': 'beta', 'status': 'beta', 'version_num': 1, 'change_count': 1, 'rollout_pct': 25, 'priority': 3, 'notes': 'Opt-in flag'}),
    ]
    summary = WorkspaceSettingAnalytics.summarize(items)
    assert summary["module"] == "settings_store"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 3
    assert isinstance(summary["status_breakdown"], dict)
    top = WorkspaceSettingAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WorkspaceSettingAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WorkspaceSettingAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_settings_store_exporters() -> None:
    items = [WorkspaceSetting(id=1, **{'name': 'feature.dark_mode', 'category': 'ui', 'status': 'enabled', 'version_num': 2, 'change_count': 3, 'rollout_pct': 100, 'priority': 2, 'notes': 'Default enabled'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'feature.dark_mode' in json_text
    assert "# Workspace Settings Export" in md_text
