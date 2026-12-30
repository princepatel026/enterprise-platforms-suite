"""Analytics and exporter tests for Recipe Manager."""
from __future__ import annotations

from app.analytics.metrics.recipes import RecipeItemAnalytics
from app.domain.models.recipes import RecipeItem
from app.infrastructure.exporters.recipes import export_csv, export_json, export_markdown


def test_recipes_analytics_summary_and_buckets() -> None:
    items = [
        RecipeItem(id=1, **{'name': 'Lemon Herb Pasta', 'category': 'dinner', 'status': 'favorite', 'times_cooked': 11, 'servings': 4, 'prep_minutes': 25, 'priority': 2, 'notes': 'Quick weeknight meal'}),
        RecipeItem(id=2, **{'name': 'Veggie Stir Fry', 'category': 'lunch', 'status': 'tested', 'times_cooked': 4, 'servings': 2, 'prep_minutes': 20, 'priority': 3, 'notes': 'High protein tofu'}),
    ]
    summary = RecipeItemAnalytics.summarize(items)
    assert summary["module"] == "recipes"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 15
    assert isinstance(summary["status_breakdown"], dict)
    top = RecipeItemAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = RecipeItemAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = RecipeItemAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_recipes_exporters() -> None:
    items = [RecipeItem(id=1, **{'name': 'Lemon Herb Pasta', 'category': 'dinner', 'status': 'favorite', 'times_cooked': 11, 'servings': 4, 'prep_minutes': 25, 'priority': 2, 'notes': 'Quick weeknight meal'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Lemon Herb Pasta' in json_text
    assert "# Recipe Manager Export" in md_text
