"""Analytics and exporter tests for Reimbursements."""
from __future__ import annotations

from app.analytics.metrics.reimburse import ExpenseClaimAnalytics
from app.domain.models.reimburse import ExpenseClaim
from app.infrastructure.exporters.reimburse import export_csv, export_json, export_markdown


def test_reimburse_analytics_summary_and_buckets() -> None:
    items = [
        ExpenseClaim(id=1, **{'name': 'Reimbursements Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Reimbursements.'}),
        ExpenseClaim(id=2, **{'name': 'Reimbursements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Reimbursements.'}),
    ]
    summary = ExpenseClaimAnalytics.summarize(items)
    assert summary["module"] == "reimburse"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 86
    assert isinstance(summary["status_breakdown"], dict)
    top = ExpenseClaimAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ExpenseClaimAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ExpenseClaimAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_reimburse_exporters() -> None:
    items = [ExpenseClaim(id=1, **{'name': 'Reimbursements Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Reimbursements.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Reimbursements Record Alpha' in json_text
    assert "# Reimbursements Export" in md_text
