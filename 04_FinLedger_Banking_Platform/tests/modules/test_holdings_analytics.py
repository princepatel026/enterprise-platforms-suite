"""Analytics and exporter tests for Holdings."""
from __future__ import annotations

from app.analytics.metrics.holdings import EquityHoldingAnalytics
from app.domain.models.holdings import EquityHolding
from app.infrastructure.exporters.holdings import export_csv, export_json, export_markdown


def test_holdings_analytics_summary_and_buckets() -> None:
    items = [
        EquityHolding(id=1, **{'name': 'Holdings Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Holdings.'}),
        EquityHolding(id=2, **{'name': 'Holdings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Holdings.'}),
    ]
    summary = EquityHoldingAnalytics.summarize(items)
    assert summary["module"] == "holdings"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 89
    assert isinstance(summary["status_breakdown"], dict)
    top = EquityHoldingAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = EquityHoldingAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = EquityHoldingAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_holdings_exporters() -> None:
    items = [EquityHolding(id=1, **{'name': 'Holdings Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Holdings.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Holdings Record Alpha' in json_text
    assert "# Holdings Export" in md_text
