"""Analytics and exporter tests for Wards."""
from __future__ import annotations

from app.analytics.metrics.wards import WardUnitAnalytics
from app.domain.models.wards import WardUnit
from app.infrastructure.exporters.wards import export_csv, export_json, export_markdown


def test_wards_analytics_summary_and_buckets() -> None:
    items = [
        WardUnit(id=1, **{'name': 'Wards Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Wards.'}),
        WardUnit(id=2, **{'name': 'Wards Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Wards.'}),
    ]
    summary = WardUnitAnalytics.summarize(items)
    assert summary["module"] == "wards"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 29
    assert isinstance(summary["status_breakdown"], dict)
    top = WardUnitAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WardUnitAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WardUnitAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_wards_exporters() -> None:
    items = [WardUnit(id=1, **{'name': 'Wards Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Wards.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Wards Record Alpha' in json_text
    assert "# Wards Export" in md_text
