"""Analytics and exporter tests for Term Deposits."""
from __future__ import annotations

from app.analytics.metrics.deposits import TermDepositAnalytics
from app.domain.models.deposits import TermDeposit
from app.infrastructure.exporters.deposits import export_csv, export_json, export_markdown


def test_deposits_analytics_summary_and_buckets() -> None:
    items = [
        TermDeposit(id=1, **{'name': 'Term Deposits Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Term Deposits.'}),
        TermDeposit(id=2, **{'name': 'Term Deposits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Term Deposits.'}),
    ]
    summary = TermDepositAnalytics.summarize(items)
    assert summary["module"] == "deposits"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 44
    assert isinstance(summary["status_breakdown"], dict)
    top = TermDepositAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TermDepositAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TermDepositAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_deposits_exporters() -> None:
    items = [TermDeposit(id=1, **{'name': 'Term Deposits Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Term Deposits.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Term Deposits Record Alpha' in json_text
    assert "# Term Deposits Export" in md_text
