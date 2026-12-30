"""Analytics and exporter tests for Payroll Runs."""
from __future__ import annotations

from app.analytics.metrics.payroll import PayrollRunAnalytics
from app.domain.models.payroll import PayrollRun
from app.infrastructure.exporters.payroll import export_csv, export_json, export_markdown


def test_payroll_analytics_summary_and_buckets() -> None:
    items = [
        PayrollRun(id=1, **{'name': 'Payroll Runs Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Payroll Runs.'}),
        PayrollRun(id=2, **{'name': 'Payroll Runs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Payroll Runs.'}),
    ]
    summary = PayrollRunAnalytics.summarize(items)
    assert summary["module"] == "payroll"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 71
    assert isinstance(summary["status_breakdown"], dict)
    top = PayrollRunAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PayrollRunAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PayrollRunAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_payroll_exporters() -> None:
    items = [PayrollRun(id=1, **{'name': 'Payroll Runs Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Payroll Runs.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Payroll Runs Record Alpha' in json_text
    assert "# Payroll Runs Export" in md_text
