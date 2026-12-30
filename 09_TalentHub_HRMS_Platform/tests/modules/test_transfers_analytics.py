"""Analytics and exporter tests for Transfers."""
from __future__ import annotations

from app.analytics.metrics.transfers import RoleTransferAnalytics
from app.domain.models.transfers import RoleTransfer
from app.infrastructure.exporters.transfers import export_csv, export_json, export_markdown


def test_transfers_analytics_summary_and_buckets() -> None:
    items = [
        RoleTransfer(id=1, **{'name': 'Transfers Record Alpha', 'category': 'lifecycle', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Transfers.'}),
        RoleTransfer(id=2, **{'name': 'Transfers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Transfers.'}),
    ]
    summary = RoleTransferAnalytics.summarize(items)
    assert summary["module"] == "transfers"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 128
    assert isinstance(summary["status_breakdown"], dict)
    top = RoleTransferAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = RoleTransferAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = RoleTransferAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_transfers_exporters() -> None:
    items = [RoleTransfer(id=1, **{'name': 'Transfers Record Alpha', 'category': 'lifecycle', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Transfers.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Transfers Record Alpha' in json_text
    assert "# Transfers Export" in md_text
