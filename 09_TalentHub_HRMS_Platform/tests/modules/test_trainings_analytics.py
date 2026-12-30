"""Analytics and exporter tests for L&D Courses."""
from __future__ import annotations

from app.analytics.metrics.trainings import TrainingCourseAnalytics
from app.domain.models.trainings import TrainingCourse
from app.infrastructure.exporters.trainings import export_csv, export_json, export_markdown


def test_trainings_analytics_summary_and_buckets() -> None:
    items = [
        TrainingCourse(id=1, **{'name': 'L&D Courses Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for L&D Courses.'}),
        TrainingCourse(id=2, **{'name': 'L&D Courses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for L&D Courses.'}),
    ]
    summary = TrainingCourseAnalytics.summarize(items)
    assert summary["module"] == "trainings"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 101
    assert isinstance(summary["status_breakdown"], dict)
    top = TrainingCourseAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TrainingCourseAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TrainingCourseAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_trainings_exporters() -> None:
    items = [TrainingCourse(id=1, **{'name': 'L&D Courses Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for L&D Courses.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'L&D Courses Record Alpha' in json_text
    assert "# L&D Courses Export" in md_text
