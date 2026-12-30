"""Analytics and exporter tests for Transactions."""
from __future__ import annotations

from app.analytics.metrics.transactions import LedgerTxAnalytics
from app.domain.models.transactions import LedgerTx
from app.infrastructure.exporters.transactions import export_csv, export_json, export_markdown


def test_transactions_analytics_summary_and_buckets() -> None:
    items = [
        LedgerTx(id=1, **{'name': 'Transactions Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Transactions.'}),
        LedgerTx(id=2, **{'name': 'Transactions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Transactions.'}),
    ]
    summary = LedgerTxAnalytics.summarize(items)
    assert summary["module"] == "transactions"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 26
    assert isinstance(summary["status_breakdown"], dict)
    top = LedgerTxAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = LedgerTxAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = LedgerTxAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_transactions_exporters() -> None:
    items = [LedgerTx(id=1, **{'name': 'Transactions Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Transactions.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Transactions Record Alpha' in json_text
    assert "# Transactions Export" in md_text
