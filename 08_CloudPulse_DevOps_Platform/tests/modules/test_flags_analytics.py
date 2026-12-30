"""Analytics and exporter tests for Feature Flags."""
from __future__ import annotations

from app.analytics.metrics.flags import FeatureFlagAnalytics
from app.domain.models.flags import FeatureFlag
from app.infrastructure.exporters.flags import export_csv, export_json, export_markdown


def test_flags_analytics_summary_and_buckets() -> None:
    items = [
        FeatureFlag(id=1, **{'name': 'Feature Flags Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Feature Flags.'}),
        FeatureFlag(id=2, **{'name': 'Feature Flags Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Feature Flags.'}),
    ]
    summary = FeatureFlagAnalytics.summarize(items)
    assert summary["module"] == "flags"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 119
    assert isinstance(summary["status_breakdown"], dict)
    top = FeatureFlagAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FeatureFlagAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FeatureFlagAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_flags_exporters() -> None:
    items = [FeatureFlag(id=1, **{'name': 'Feature Flags Record Alpha', 'category': 'delivery', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Feature Flags.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Feature Flags Record Alpha' in json_text
    assert "# Feature Flags Export" in md_text
