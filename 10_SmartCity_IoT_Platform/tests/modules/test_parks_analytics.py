"""Analytics and exporter tests for Parks & Green."""
from __future__ import annotations

from app.analytics.metrics.parks import PublicParkAnalytics
from app.domain.models.parks import PublicPark
from app.infrastructure.exporters.parks import export_csv, export_json, export_markdown


def test_parks_analytics_summary_and_buckets() -> None:
    items = [
        PublicPark(id=1, **{'name': 'Parks & Green Record Alpha', 'category': 'city', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Parks & Green.'}),
        PublicPark(id=2, **{'name': 'Parks & Green Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Parks & Green.'}),
    ]
    summary = PublicParkAnalytics.summarize(items)
    assert summary["module"] == "parks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 98
    assert isinstance(summary["status_breakdown"], dict)
    top = PublicParkAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PublicParkAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PublicParkAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_parks_exporters() -> None:
    items = [PublicPark(id=1, **{'name': 'Parks & Green Record Alpha', 'category': 'city', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Parks & Green.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Parks & Green Record Alpha' in json_text
    assert "# Parks & Green Export" in md_text
