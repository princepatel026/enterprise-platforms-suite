"""Analytics and exporter tests for Workout Logger."""
from __future__ import annotations

from app.analytics.metrics.workouts import WorkoutLogAnalytics
from app.domain.models.workouts import WorkoutLog
from app.infrastructure.exporters.workouts import export_csv, export_json, export_markdown


def test_workouts_analytics_summary_and_buckets() -> None:
    items = [
        WorkoutLog(id=1, **{'name': 'Upper Body Strength', 'category': 'strength', 'status': 'completed', 'volume_kg': 2400, 'sets_completed': 16, 'target_volume_kg': 2000, 'priority': 2, 'notes': 'Progressive overload'}),
        WorkoutLog(id=2, **{'name': 'Zone 2 Cardio', 'category': 'cardio', 'status': 'pr_day', 'volume_kg': 600, 'sets_completed': 1, 'target_volume_kg': 500, 'priority': 3, 'notes': '45m steady pace'}),
    ]
    summary = WorkoutLogAnalytics.summarize(items)
    assert summary["module"] == "workouts"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 3000
    assert isinstance(summary["status_breakdown"], dict)
    top = WorkoutLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = WorkoutLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = WorkoutLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_workouts_exporters() -> None:
    items = [WorkoutLog(id=1, **{'name': 'Upper Body Strength', 'category': 'strength', 'status': 'completed', 'volume_kg': 2400, 'sets_completed': 16, 'target_volume_kg': 2000, 'priority': 2, 'notes': 'Progressive overload'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Upper Body Strength' in json_text
    assert "# Workout Logger Export" in md_text
