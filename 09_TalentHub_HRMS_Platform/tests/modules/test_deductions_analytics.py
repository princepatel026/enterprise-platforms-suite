"""Analytics and exporter tests for Deductions."""
from __future__ import annotations

from app.analytics.metrics.deductions import TaxDeductionAnalytics
from app.domain.models.deductions import TaxDeduction
from app.infrastructure.exporters.deductions import export_csv, export_json, export_markdown


def test_deductions_analytics_summary_and_buckets() -> None:
    items = [
        TaxDeduction(id=1, **{'name': 'Deductions Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Deductions.'}),
        TaxDeduction(id=2, **{'name': 'Deductions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Deductions.'}),
    ]
    summary = TaxDeductionAnalytics.summarize(items)
    assert summary["module"] == "deductions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 80
    assert isinstance(summary["status_breakdown"], dict)
    top = TaxDeductionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TaxDeductionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TaxDeductionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_deductions_exporters() -> None:
    items = [TaxDeduction(id=1, **{'name': 'Deductions Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Deductions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Deductions Record Alpha' in json_text
    assert "# Deductions Export" in md_text
