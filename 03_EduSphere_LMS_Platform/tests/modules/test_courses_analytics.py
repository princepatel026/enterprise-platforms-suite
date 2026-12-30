"""Analytics and exporter tests for Courses."""
from __future__ import annotations

from app.analytics.metrics.courses import CourseCatalogAnalytics
from app.domain.models.courses import CourseCatalog
from app.infrastructure.exporters.courses import export_csv, export_json, export_markdown


def test_courses_analytics_summary_and_buckets() -> None:
    items = [
        CourseCatalog(id=1, **{'name': 'Courses Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Courses.'}),
        CourseCatalog(id=2, **{'name': 'Courses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Courses.'}),
    ]
    summary = CourseCatalogAnalytics.summarize(items)
    assert summary["module"] == "courses"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 29
    assert isinstance(summary["status_breakdown"], dict)
    top = CourseCatalogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CourseCatalogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CourseCatalogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_courses_exporters() -> None:
    items = [CourseCatalog(id=1, **{'name': 'Courses Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Courses.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Courses Record Alpha' in json_text
    assert "# Courses Export" in md_text
