"""Analytics and exporter tests for Departments."""
from __future__ import annotations

from app.analytics.metrics.departments import DepartmentAnalytics
from app.domain.models.departments import Department
from app.infrastructure.exporters.departments import export_csv, export_json, export_markdown


def test_departments_analytics_summary_and_buckets() -> None:
    items = [
        Department(id=1, **{'name': 'Departments Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Departments.'}),
        Department(id=2, **{'name': 'Departments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Departments.'}),
    ]
    summary = DepartmentAnalytics.summarize(items)
    assert summary["module"] == "departments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 26
    assert isinstance(summary["status_breakdown"], dict)
    top = DepartmentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DepartmentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DepartmentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_departments_exporters() -> None:
    items = [Department(id=1, **{'name': 'Departments Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Departments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Departments Record Alpha' in json_text
    assert "# Departments Export" in md_text
