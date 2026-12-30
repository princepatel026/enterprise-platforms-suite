"""Analytics and exporter tests for Departments."""
from __future__ import annotations

from app.analytics.metrics.departments import OrgDepartmentAnalytics
from app.domain.models.departments import OrgDepartment
from app.infrastructure.exporters.departments import export_csv, export_json, export_markdown


def test_departments_analytics_summary_and_buckets() -> None:
    items = [
        OrgDepartment(id=1, **{'name': 'Departments Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Departments.'}),
        OrgDepartment(id=2, **{'name': 'Departments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Departments.'}),
    ]
    summary = OrgDepartmentAnalytics.summarize(items)
    assert summary["module"] == "departments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 23
    assert isinstance(summary["status_breakdown"], dict)
    top = OrgDepartmentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = OrgDepartmentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = OrgDepartmentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_departments_exporters() -> None:
    items = [OrgDepartment(id=1, **{'name': 'Departments Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Departments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Departments Record Alpha' in json_text
    assert "# Departments Export" in md_text
