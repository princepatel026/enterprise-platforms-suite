"""Analytics and exporter tests for Stock Levels."""
from __future__ import annotations

from app.analytics.metrics.stock_levels import StockBalanceAnalytics
from app.domain.models.stock_levels import StockBalance
from app.infrastructure.exporters.stock_levels import export_csv, export_json, export_markdown


def test_stock_levels_analytics_summary_and_buckets() -> None:
    items = [
        StockBalance(id=1, **{'name': 'Stock Levels Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Stock Levels.'}),
        StockBalance(id=2, **{'name': 'Stock Levels Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Stock Levels.'}),
    ]
    summary = StockBalanceAnalytics.summarize(items)
    assert summary["module"] == "stock_levels"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 83
    assert isinstance(summary["status_breakdown"], dict)
    top = StockBalanceAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = StockBalanceAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = StockBalanceAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_stock_levels_exporters() -> None:
    items = [StockBalance(id=1, **{'name': 'Stock Levels Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Stock Levels.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Stock Levels Record Alpha' in json_text
    assert "# Stock Levels Export" in md_text
