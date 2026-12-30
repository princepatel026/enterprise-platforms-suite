"""Analytics and exporter tests for Employees."""
from __future__ import annotations

from app.analytics.metrics.employees import EmployeeRecordAnalytics
from app.domain.models.employees import EmployeeRecord
from app.infrastructure.exporters.employees import export_csv, export_json, export_markdown


def test_employees_analytics_summary_and_buckets() -> None:
    items = [
        EmployeeRecord(id=1, **{'name': 'Employees Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Employees.'}),
        EmployeeRecord(id=2, **{'name': 'Employees Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Employees.'}),
    ]
    summary = EmployeeRecordAnalytics.summarize(items)
    assert summary["module"] == "employees"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 20
    assert isinstance(summary["status_breakdown"], dict)
    top = EmployeeRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = EmployeeRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = EmployeeRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_employees_exporters() -> None:
    items = [EmployeeRecord(id=1, **{'name': 'Employees Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Employees.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Employees Record Alpha' in json_text
    assert "# Employees Export" in md_text
