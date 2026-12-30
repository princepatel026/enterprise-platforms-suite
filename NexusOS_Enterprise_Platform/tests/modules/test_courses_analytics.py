"""Analytics and exporter tests for Course Progress Tracker."""
from __future__ import annotations

from app.analytics.metrics.courses import CourseRecordAnalytics
from app.domain.models.courses import CourseRecord
from app.infrastructure.exporters.courses import export_csv, export_json, export_markdown


def test_courses_analytics_summary_and_buckets() -> None:
    items = [
        CourseRecord(id=1, **{'name': 'System Design Fundamentals', 'category': 'architecture', 'status': 'in_progress', 'lessons_done': 12, 'hours_spent': 14, 'lessons_total': 20, 'priority': 1, 'notes': 'Distributed caching'}),
        CourseRecord(id=2, **{'name': 'Advanced SQL Tuning', 'category': 'database', 'status': 'enrolled', 'lessons_done': 2, 'hours_spent': 2, 'lessons_total': 15, 'priority': 3, 'notes': 'Indexes and query plans'}),
    ]
    summary = CourseRecordAnalytics.summarize(items)
    assert summary["module"] == "courses"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 14
    assert isinstance(summary["status_breakdown"], dict)
    top = CourseRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CourseRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CourseRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_courses_exporters() -> None:
    items = [CourseRecord(id=1, **{'name': 'System Design Fundamentals', 'category': 'architecture', 'status': 'in_progress', 'lessons_done': 12, 'hours_spent': 14, 'lessons_total': 20, 'priority': 1, 'notes': 'Distributed caching'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'System Design Fundamentals' in json_text
    assert "# Course Progress Tracker Export" in md_text
