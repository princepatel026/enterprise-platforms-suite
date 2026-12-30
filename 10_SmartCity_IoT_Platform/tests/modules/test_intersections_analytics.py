"""Analytics and exporter tests for Intersections."""
from __future__ import annotations

from app.analytics.metrics.intersections import IntersectionAnalytics
from app.domain.models.intersections import Intersection
from app.infrastructure.exporters.intersections import export_csv, export_json, export_markdown


def test_intersections_analytics_summary_and_buckets() -> None:
    items = [
        Intersection(id=1, **{'name': 'Intersections Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Intersections.'}),
        Intersection(id=2, **{'name': 'Intersections Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Intersections.'}),
    ]
    summary = IntersectionAnalytics.summarize(items)
    assert summary["module"] == "intersections"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 32
    assert isinstance(summary["status_breakdown"], dict)
    top = IntersectionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = IntersectionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = IntersectionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_intersections_exporters() -> None:
    items = [Intersection(id=1, **{'name': 'Intersections Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Intersections.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Intersections Record Alpha' in json_text
    assert "# Intersections Export" in md_text
