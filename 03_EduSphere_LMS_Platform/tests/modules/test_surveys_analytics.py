"""Analytics and exporter tests for Course Surveys."""
from __future__ import annotations

from app.analytics.metrics.surveys import CourseSurveyAnalytics
from app.domain.models.surveys import CourseSurvey
from app.infrastructure.exporters.surveys import export_csv, export_json, export_markdown


def test_surveys_analytics_summary_and_buckets() -> None:
    items = [
        CourseSurvey(id=1, **{'name': 'Course Surveys Record Alpha', 'category': 'quality', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Course Surveys.'}),
        CourseSurvey(id=2, **{'name': 'Course Surveys Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Course Surveys.'}),
    ]
    summary = CourseSurveyAnalytics.summarize(items)
    assert summary["module"] == "surveys"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 128
    assert isinstance(summary["status_breakdown"], dict)
    top = CourseSurveyAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = CourseSurveyAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = CourseSurveyAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_surveys_exporters() -> None:
    items = [CourseSurvey(id=1, **{'name': 'Course Surveys Record Alpha', 'category': 'quality', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Course Surveys.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Course Surveys Record Alpha' in json_text
    assert "# Course Surveys Export" in md_text
