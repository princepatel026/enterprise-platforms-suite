"""Analytics and exporter tests for City Permits."""
from __future__ import annotations

from app.analytics.metrics.permits import CityPermitAnalytics
from app.domain.models.permits import CityPermit
from app.infrastructure.exporters.permits import export_csv, export_json, export_markdown


def test_permits_analytics_summary_and_buckets() -> None:
    items = [
        CityPermit(id=1, **{'name': 'City Permits Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for City Permits.'}),
        CityPermit(id=2, **{'name': 'City Permits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for City Permits.'}),
    ]
    summary = CityPermitAnalytics.summarize(items)
    assert summary["module"] == "permits"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 101
    assert isinstance(summary["status_breakdown"], dict)
    top = CityPermitAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CityPermitAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CityPermitAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_permits_exporters() -> None:
    items = [CityPermit(id=1, **{'name': 'City Permits Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for City Permits.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'City Permits Record Alpha' in json_text
    assert "# City Permits Export" in md_text
