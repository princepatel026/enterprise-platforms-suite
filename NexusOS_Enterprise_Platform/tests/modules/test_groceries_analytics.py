"""Analytics and exporter tests for Grocery List."""
from __future__ import annotations

from app.analytics.metrics.groceries import GroceryItemAnalytics
from app.domain.models.groceries import GroceryItem
from app.infrastructure.exporters.groceries import export_csv, export_json, export_markdown


def test_groceries_analytics_summary_and_buckets() -> None:
    items = [
        GroceryItem(id=1, **{'name': 'Rolled Oats', 'category': 'pantry', 'status': 'needed', 'quantity': 1, 'est_cost_cents': 450, 'target_quantity': 2, 'priority': 2, 'notes': '1kg bag'}),
        GroceryItem(id=2, **{'name': 'Olive Oil', 'category': 'cooking', 'status': 'bought', 'quantity': 1, 'est_cost_cents': 1200, 'target_quantity': 1, 'priority': 3, 'notes': 'Extra virgin'}),
    ]
    summary = GroceryItemAnalytics.summarize(items)
    assert summary["module"] == "groceries"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 2
    assert isinstance(summary["status_breakdown"], dict)
    top = GroceryItemAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = GroceryItemAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = GroceryItemAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_groceries_exporters() -> None:
    items = [GroceryItem(id=1, **{'name': 'Rolled Oats', 'category': 'pantry', 'status': 'needed', 'quantity': 1, 'est_cost_cents': 450, 'target_quantity': 2, 'priority': 2, 'notes': '1kg bag'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Rolled Oats' in json_text
    assert "# Grocery List Export" in md_text
