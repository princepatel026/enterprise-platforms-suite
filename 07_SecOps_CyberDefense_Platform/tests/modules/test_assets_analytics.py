"""Analytics and exporter tests for Host Assets."""
from __future__ import annotations

from app.analytics.metrics.assets import ProtectedHostAnalytics
from app.domain.models.assets import ProtectedHost
from app.infrastructure.exporters.assets import export_csv, export_json, export_markdown


def test_assets_analytics_summary_and_buckets() -> None:
    items = [
        ProtectedHost(id=1, **{'name': 'Host Assets Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Host Assets.'}),
        ProtectedHost(id=2, **{'name': 'Host Assets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Host Assets.'}),
    ]
    summary = ProtectedHostAnalytics.summarize(items)
    assert summary["module"] == "assets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 29
    assert isinstance(summary["status_breakdown"], dict)
    top = ProtectedHostAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ProtectedHostAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ProtectedHostAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_assets_exporters() -> None:
    items = [ProtectedHost(id=1, **{'name': 'Host Assets Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Host Assets.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Host Assets Record Alpha' in json_text
    assert "# Host Assets Export" in md_text
