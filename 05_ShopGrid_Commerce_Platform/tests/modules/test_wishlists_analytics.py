"""Analytics and exporter tests for Wishlists."""
from __future__ import annotations

from app.analytics.metrics.wishlists import WishlistItemAnalytics
from app.domain.models.wishlists import WishlistItem
from app.infrastructure.exporters.wishlists import export_csv, export_json, export_markdown


def test_wishlists_analytics_summary_and_buckets() -> None:
    items = [
        WishlistItem(id=1, **{'name': 'Wishlists Record Alpha', 'category': 'crm', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Wishlists.'}),
        WishlistItem(id=2, **{'name': 'Wishlists Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Wishlists.'}),
    ]
    summary = WishlistItemAnalytics.summarize(items)
    assert summary["module"] == "wishlists"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 47
    assert isinstance(summary["status_breakdown"], dict)
    top = WishlistItemAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WishlistItemAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WishlistItemAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_wishlists_exporters() -> None:
    items = [WishlistItem(id=1, **{'name': 'Wishlists Record Alpha', 'category': 'crm', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Wishlists.'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Wishlists Record Alpha' in json_text
    assert "# Wishlists Export" in md_text
