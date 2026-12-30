"""Analytics and exporter tests for Transfers."""
from __future__ import annotations

from app.analytics.metrics.transfers import WireTransferAnalytics
from app.domain.models.transfers import WireTransfer
from app.infrastructure.exporters.transfers import export_csv, export_json, export_markdown


def test_transfers_analytics_summary_and_buckets() -> None:
    items = [
        WireTransfer(id=1, **{'name': 'Transfers Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Transfers.'}),
        WireTransfer(id=2, **{'name': 'Transfers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Transfers.'}),
    ]
    summary = WireTransferAnalytics.summarize(items)
    assert summary["module"] == "transfers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 38
    assert isinstance(summary["status_breakdown"], dict)
    top = WireTransferAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WireTransferAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WireTransferAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_transfers_exporters() -> None:
    items = [WireTransfer(id=1, **{'name': 'Transfers Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Transfers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Transfers Record Alpha' in json_text
    assert "# Transfers Export" in md_text
