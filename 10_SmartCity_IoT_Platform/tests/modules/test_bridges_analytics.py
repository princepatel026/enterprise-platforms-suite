"""Analytics and exporter tests for Bridge Health."""
from __future__ import annotations

from app.analytics.metrics.bridges import BridgeHealthAnalytics
from app.domain.models.bridges import BridgeHealth
from app.infrastructure.exporters.bridges import export_csv, export_json, export_markdown


def test_bridges_analytics_summary_and_buckets() -> None:
    items = [
        BridgeHealth(id=1, **{'name': 'Bridge Health Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Bridge Health.'}),
        BridgeHealth(id=2, **{'name': 'Bridge Health Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Bridge Health.'}),
    ]
    summary = BridgeHealthAnalytics.summarize(items)
    assert summary["module"] == "bridges"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 122
    assert isinstance(summary["status_breakdown"], dict)
    top = BridgeHealthAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BridgeHealthAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BridgeHealthAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_bridges_exporters() -> None:
    items = [BridgeHealth(id=1, **{'name': 'Bridge Health Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Bridge Health.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Bridge Health Record Alpha' in json_text
    assert "# Bridge Health Export" in md_text
