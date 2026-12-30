"""Analytics and exporter tests for Repayments."""
from __future__ import annotations

from app.analytics.metrics.repayments import LoanRepaymentAnalytics
from app.domain.models.repayments import LoanRepayment
from app.infrastructure.exporters.repayments import export_csv, export_json, export_markdown


def test_repayments_analytics_summary_and_buckets() -> None:
    items = [
        LoanRepayment(id=1, **{'name': 'Repayments Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Repayments.'}),
        LoanRepayment(id=2, **{'name': 'Repayments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Repayments.'}),
    ]
    summary = LoanRepaymentAnalytics.summarize(items)
    assert summary["module"] == "repayments"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 50
    assert isinstance(summary["status_breakdown"], dict)
    top = LoanRepaymentAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LoanRepaymentAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LoanRepaymentAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_repayments_exporters() -> None:
    items = [LoanRepayment(id=1, **{'name': 'Repayments Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Repayments.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Repayments Record Alpha' in json_text
    assert "# Repayments Export" in md_text
