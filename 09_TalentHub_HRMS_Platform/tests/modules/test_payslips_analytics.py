"""Analytics and exporter tests for Payslips."""
from __future__ import annotations

from app.analytics.metrics.payslips import PayslipRecordAnalytics
from app.domain.models.payslips import PayslipRecord
from app.infrastructure.exporters.payslips import export_csv, export_json, export_markdown


def test_payslips_analytics_summary_and_buckets() -> None:
    items = [
        PayslipRecord(id=1, **{'name': 'Payslips Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Payslips.'}),
        PayslipRecord(id=2, **{'name': 'Payslips Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Payslips.'}),
    ]
    summary = PayslipRecordAnalytics.summarize(items)
    assert summary["module"] == "payslips"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 74
    assert isinstance(summary["status_breakdown"], dict)
    top = PayslipRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PayslipRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PayslipRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_payslips_exporters() -> None:
    items = [PayslipRecord(id=1, **{'name': 'Payslips Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Payslips.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Payslips Record Alpha' in json_text
    assert "# Payslips Export" in md_text
