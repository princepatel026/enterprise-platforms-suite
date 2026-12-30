"""Analytics and exporter tests for Students."""
from __future__ import annotations

from app.analytics.metrics.students import StudentProfileAnalytics
from app.domain.models.students import StudentProfile
from app.infrastructure.exporters.students import export_csv, export_json, export_markdown


def test_students_analytics_summary_and_buckets() -> None:
    items = [
        StudentProfile(id=1, **{'name': 'Students Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Students.'}),
        StudentProfile(id=2, **{'name': 'Students Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Students.'}),
    ]
    summary = StudentProfileAnalytics.summarize(items)
    assert summary["module"] == "students"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 20
    assert isinstance(summary["status_breakdown"], dict)
    top = StudentProfileAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = StudentProfileAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = StudentProfileAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_students_exporters() -> None:
    items = [StudentProfile(id=1, **{'name': 'Students Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Students.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Students Record Alpha' in json_text
    assert "# Students Export" in md_text
