"""Analytics and exporter tests for Wallets."""
from __future__ import annotations

from app.analytics.metrics.wallets import DigitalWalletAnalytics
from app.domain.models.wallets import DigitalWallet
from app.infrastructure.exporters.wallets import export_csv, export_json, export_markdown


def test_wallets_analytics_summary_and_buckets() -> None:
    items = [
        DigitalWallet(id=1, **{'name': 'Wallets Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Wallets.'}),
        DigitalWallet(id=2, **{'name': 'Wallets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Wallets.'}),
    ]
    summary = DigitalWalletAnalytics.summarize(items)
    assert summary["module"] == "wallets"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 32
    assert isinstance(summary["status_breakdown"], dict)
    top = DigitalWalletAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = DigitalWalletAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = DigitalWalletAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_wallets_exporters() -> None:
    items = [DigitalWallet(id=1, **{'name': 'Wallets Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Wallets.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Wallets Record Alpha' in json_text
    assert "# Wallets Export" in md_text
