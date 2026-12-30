"""Analytics and exporter tests for Habit Tracker."""
from __future__ import annotations

from app.analytics.metrics.habits import HabitAnalytics
from app.domain.models.habits import Habit
from app.infrastructure.exporters.habits import export_csv, export_json, export_markdown


def test_habits_analytics_summary_and_buckets() -> None:
    items = [
        Habit(id=1, **{'name': 'Morning Run', 'category': 'health', 'status': 'active', 'streak': 7, 'best_streak': 14, 'target_per_week': 5, 'priority': 2, 'notes': '5km outdoor jog'}),
        Habit(id=2, **{'name': 'Read 20 Pages', 'category': 'learning', 'status': 'paused', 'streak': 3, 'best_streak': 9, 'target_per_week': 6, 'priority': 3, 'notes': 'Non-fiction before bed'}),
    ]
    summary = HabitAnalytics.summarize(items)
    assert summary["module"] == "habits"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 10
    assert isinstance(summary["status_breakdown"], dict)
    top = HabitAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HabitAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HabitAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_habits_exporters() -> None:
    items = [Habit(id=1, **{'name': 'Morning Run', 'category': 'health', 'status': 'active', 'streak': 7, 'best_streak': 14, 'target_per_week': 5, 'priority': 2, 'notes': '5km outdoor jog'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Morning Run' in json_text
    assert "# Habit Tracker Export" in md_text
