"""Analytics and exporter tests for Escrow Holds."""
from __future__ import annotations

from app.analytics.metrics.escrows import EscrowHoldAnalytics
from app.domain.models.escrows import EscrowHold
from app.infrastructure.exporters.escrows import export_csv, export_json, export_markdown


def test_escrows_analytics_summary_and_buckets() -> None:
    items = [
        EscrowHold(id=1, **{'name': 'Escrow Holds Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Escrow Holds.'}),
        EscrowHold(id=2, **{'name': 'Escrow Holds Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Escrow Holds.'}),
    ]
    summary = EscrowHoldAnalytics.summarize(items)
    assert summary["module"] == "escrows"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 104
    assert isinstance(summary["status_breakdown"], dict)
    top = EscrowHoldAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = EscrowHoldAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = EscrowHoldAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_escrows_exporters() -> None:
    items = [EscrowHold(id=1, **{'name': 'Escrow Holds Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Escrow Holds.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Escrow Holds Record Alpha' in json_text
    assert "# Escrow Holds Export" in md_text
