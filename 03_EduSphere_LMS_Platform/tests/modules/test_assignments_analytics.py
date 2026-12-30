"""Analytics and exporter tests for Assignments."""
from __future__ import annotations

from app.analytics.metrics.assignments import AssignmentAnalytics
from app.domain.models.assignments import Assignment
from app.infrastructure.exporters.assignments import export_csv, export_json, export_markdown


def test_assignments_analytics_summary_and_buckets() -> None:
    items = [
        Assignment(id=1, **{'name': 'Assignments Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Assignments.'}),
        Assignment(id=2, **{'name': 'Assignments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Assignments.'}),
    ]
    summary = AssignmentAnalytics.summarize(items)
    assert summary["module"] == "assignments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 35
    assert isinstance(summary["status_breakdown"], dict)
    top = AssignmentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = AssignmentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = AssignmentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_assignments_exporters() -> None:
    items = [Assignment(id=1, **{'name': 'Assignments Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Assignments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Assignments Record Alpha' in json_text
    assert "# Assignments Export" in md_text
