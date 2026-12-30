"""Analytics and exporter tests for Payouts."""
from __future__ import annotations

from app.analytics.metrics.payouts import PayoutBatchAnalytics
from app.domain.models.payouts import PayoutBatch
from app.infrastructure.exporters.payouts import export_csv, export_json, export_markdown


def test_payouts_analytics_summary_and_buckets() -> None:
    items = [
        PayoutBatch(id=1, **{'name': 'Payouts Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Payouts.'}),
        PayoutBatch(id=2, **{'name': 'Payouts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Payouts.'}),
    ]
    summary = PayoutBatchAnalytics.summarize(items)
    assert summary["module"] == "payouts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 41
    assert isinstance(summary["status_breakdown"], dict)
    top = PayoutBatchAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PayoutBatchAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PayoutBatchAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_payouts_exporters() -> None:
    items = [PayoutBatch(id=1, **{'name': 'Payouts Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Payouts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Payouts Record Alpha' in json_text
    assert "# Payouts Export" in md_text
