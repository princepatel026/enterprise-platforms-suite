"""Analytics and exporter tests for Grades."""
from __future__ import annotations

from app.analytics.metrics.grades import GradeRecordAnalytics
from app.domain.models.grades import GradeRecord
from app.infrastructure.exporters.grades import export_csv, export_json, export_markdown


def test_grades_analytics_summary_and_buckets() -> None:
    items = [
        GradeRecord(id=1, **{'name': 'Grades Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Grades.'}),
        GradeRecord(id=2, **{'name': 'Grades Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Grades.'}),
    ]
    summary = GradeRecordAnalytics.summarize(items)
    assert summary["module"] == "grades"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 44
    assert isinstance(summary["status_breakdown"], dict)
    top = GradeRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = GradeRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = GradeRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_grades_exporters() -> None:
    items = [GradeRecord(id=1, **{'name': 'Grades Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Grades.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Grades Record Alpha' in json_text
    assert "# Grades Export" in md_text
