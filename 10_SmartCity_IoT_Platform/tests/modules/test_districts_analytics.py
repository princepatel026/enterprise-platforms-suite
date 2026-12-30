"""Analytics and exporter tests for City Districts."""
from __future__ import annotations

from app.analytics.metrics.districts import CityDistrictAnalytics
from app.domain.models.districts import CityDistrict
from app.infrastructure.exporters.districts import export_csv, export_json, export_markdown


def test_districts_analytics_summary_and_buckets() -> None:
    items = [
        CityDistrict(id=1, **{'name': 'City Districts Record Alpha', 'category': 'city', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for City Districts.'}),
        CityDistrict(id=2, **{'name': 'City Districts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for City Districts.'}),
    ]
    summary = CityDistrictAnalytics.summarize(items)
    assert summary["module"] == "districts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 26
    assert isinstance(summary["status_breakdown"], dict)
    top = CityDistrictAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CityDistrictAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CityDistrictAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_districts_exporters() -> None:
    items = [CityDistrict(id=1, **{'name': 'City Districts Record Alpha', 'category': 'city', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for City Districts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'City Districts Record Alpha' in json_text
    assert "# City Districts Export" in md_text
