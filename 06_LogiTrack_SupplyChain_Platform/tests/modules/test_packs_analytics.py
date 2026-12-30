"""Analytics and exporter tests for Pack Jobs."""
from __future__ import annotations

from app.analytics.metrics.packs import PackStationAnalytics
from app.domain.models.packs import PackStation
from app.infrastructure.exporters.packs import export_csv, export_json, export_markdown


def test_packs_analytics_summary_and_buckets() -> None:
    items = [
        PackStation(id=1, **{'name': 'Pack Jobs Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Pack Jobs.'}),
        PackStation(id=2, **{'name': 'Pack Jobs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Pack Jobs.'}),
    ]
    summary = PackStationAnalytics.summarize(items)
    assert summary["module"] == "packs"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 80
    assert isinstance(summary["status_breakdown"], dict)
    top = PackStationAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PackStationAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PackStationAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_packs_exporters() -> None:
    items = [PackStation(id=1, **{'name': 'Pack Jobs Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Pack Jobs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Pack Jobs Record Alpha' in json_text
    assert "# Pack Jobs Export" in md_text
