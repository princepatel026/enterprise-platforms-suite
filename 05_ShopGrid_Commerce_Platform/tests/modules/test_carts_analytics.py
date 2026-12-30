"""Analytics and exporter tests for Carts."""
from __future__ import annotations

from app.analytics.metrics.carts import ShoppingCartAnalytics
from app.domain.models.carts import ShoppingCart
from app.infrastructure.exporters.carts import export_csv, export_json, export_markdown


def test_carts_analytics_summary_and_buckets() -> None:
    items = [
        ShoppingCart(id=1, **{'name': 'Carts Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Carts.'}),
        ShoppingCart(id=2, **{'name': 'Carts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Carts.'}),
    ]
    summary = ShoppingCartAnalytics.summarize(items)
    assert summary["module"] == "carts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 44
    assert isinstance(summary["status_breakdown"], dict)
    top = ShoppingCartAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = ShoppingCartAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = ShoppingCartAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_carts_exporters() -> None:
    items = [ShoppingCart(id=1, **{'name': 'Carts Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Carts.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Carts Record Alpha' in json_text
    assert "# Carts Export" in md_text
