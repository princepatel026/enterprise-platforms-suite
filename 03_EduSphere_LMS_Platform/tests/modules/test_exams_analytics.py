"""Analytics and exporter tests for Exams."""
from __future__ import annotations

from app.analytics.metrics.exams import ExamScheduleAnalytics
from app.domain.models.exams import ExamSchedule
from app.infrastructure.exporters.exams import export_csv, export_json, export_markdown


def test_exams_analytics_summary_and_buckets() -> None:
    items = [
        ExamSchedule(id=1, **{'name': 'Exams Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Exams.'}),
        ExamSchedule(id=2, **{'name': 'Exams Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Exams.'}),
    ]
    summary = ExamScheduleAnalytics.summarize(items)
    assert summary["module"] == "exams"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 41
    assert isinstance(summary["status_breakdown"], dict)
    top = ExamScheduleAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ExamScheduleAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ExamScheduleAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_exams_exporters() -> None:
    items = [ExamSchedule(id=1, **{'name': 'Exams Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Exams.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Exams Record Alpha' in json_text
    assert "# Exams Export" in md_text
