"""Analytics and exporter tests for Loans."""
from __future__ import annotations

from app.analytics.metrics.loans import LoanAccountAnalytics
from app.domain.models.loans import LoanAccount
from app.infrastructure.exporters.loans import export_csv, export_json, export_markdown


def test_loans_analytics_summary_and_buckets() -> None:
    items = [
        LoanAccount(id=1, **{'name': 'Loans Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Loans.'}),
        LoanAccount(id=2, **{'name': 'Loans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Loans.'}),
    ]
    summary = LoanAccountAnalytics.summarize(items)
    assert summary["module"] == "loans"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 47
    assert isinstance(summary["status_breakdown"], dict)
    top = LoanAccountAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LoanAccountAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LoanAccountAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_loans_exporters() -> None:
    items = [LoanAccount(id=1, **{'name': 'Loans Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Loans.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Loans Record Alpha' in json_text
    assert "# Loans Export" in md_text
