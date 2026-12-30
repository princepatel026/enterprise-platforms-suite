"""Analytics and exporter tests for Meal & Nutrition Log."""
from __future__ import annotations

from app.analytics.metrics.meals import MealLogAnalytics
from app.domain.models.meals import MealLog
from app.infrastructure.exporters.meals import export_csv, export_json, export_markdown


def test_meals_analytics_summary_and_buckets() -> None:
    items = [
        MealLog(id=1, **{'name': 'Grilled Chicken Bowl', 'category': 'lunch', 'status': 'balanced', 'calories': 580, 'protein_grams': 46, 'target_calories': 600, 'priority': 2, 'notes': 'Brown rice & greens'}),
        MealLog(id=2, **{'name': 'Greek Yogurt Parfait', 'category': 'breakfast', 'status': 'logged', 'calories': 320, 'protein_grams': 24, 'target_calories': 400, 'priority': 3, 'notes': 'Berries and oats'}),
    ]
    summary = MealLogAnalytics.summarize(items)
    assert summary["module"] == "meals"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 900
    assert isinstance(summary["status_breakdown"], dict)
    top = MealLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = MealLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = MealLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_meals_exporters() -> None:
    items = [MealLog(id=1, **{'name': 'Grilled Chicken Bowl', 'category': 'lunch', 'status': 'balanced', 'calories': 580, 'protein_grams': 46, 'target_calories': 600, 'priority': 2, 'notes': 'Brown rice & greens'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Grilled Chicken Bowl' in json_text
    assert "# Meal & Nutrition Log Export" in md_text
