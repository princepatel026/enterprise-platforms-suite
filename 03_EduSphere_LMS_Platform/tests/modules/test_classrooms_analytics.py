"""Analytics and exporter tests for Classrooms."""
from __future__ import annotations

from app.analytics.metrics.classrooms import ClassroomAnalytics
from app.domain.models.classrooms import Classroom
from app.infrastructure.exporters.classrooms import export_csv, export_json, export_markdown


def test_classrooms_analytics_summary_and_buckets() -> None:
    items = [
        Classroom(id=1, **{'name': 'Classrooms Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Classrooms.'}),
        Classroom(id=2, **{'name': 'Classrooms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Classrooms.'}),
    ]
    summary = ClassroomAnalytics.summarize(items)
    assert summary["module"] == "classrooms"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 50
    assert isinstance(summary["status_breakdown"], dict)
    top = ClassroomAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ClassroomAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ClassroomAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_classrooms_exporters() -> None:
    items = [Classroom(id=1, **{'name': 'Classrooms Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Classrooms.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Classrooms Record Alpha' in json_text
    assert "# Classrooms Export" in md_text
