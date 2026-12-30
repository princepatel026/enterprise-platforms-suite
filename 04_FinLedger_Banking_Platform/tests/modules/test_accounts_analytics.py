"""Analytics and exporter tests for Accounts."""
from __future__ import annotations

from app.analytics.metrics.accounts import BankAccountAnalytics
from app.domain.models.accounts import BankAccount
from app.infrastructure.exporters.accounts import export_csv, export_json, export_markdown


def test_accounts_analytics_summary_and_buckets() -> None:
    items = [
        BankAccount(id=1, **{'name': 'Accounts Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Accounts.'}),
        BankAccount(id=2, **{'name': 'Accounts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Accounts.'}),
    ]
    summary = BankAccountAnalytics.summarize(items)
    assert summary["module"] == "accounts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 20
    assert isinstance(summary["status_breakdown"], dict)
    top = BankAccountAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = BankAccountAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = BankAccountAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_accounts_exporters() -> None:
    items = [BankAccount(id=1, **{'name': 'Accounts Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Accounts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Accounts Record Alpha' in json_text
    assert "# Accounts Export" in md_text
