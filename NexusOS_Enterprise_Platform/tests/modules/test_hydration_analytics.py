"""Analytics and exporter tests for Hydration Tracker."""
from __future__ import annotations

from app.analytics.metrics.hydration import HydrationLogAnalytics
from app.domain.models.hydration import HydrationLog
from app.infrastructure.exporters.hydration import export_csv, export_json, export_markdown


def test_hydration_analytics_summary_and_buckets() -> None:
    items = [
        HydrationLog(id=1, **{'name': 'Morning Hydration', 'category': 'water', 'status': 'on_track', 'amount_ml': 500, 'electrolyte_score': 3, 'daily_goal_ml': 2500, 'priority': 2, 'notes': 'With lemon'}),
        HydrationLog(id=2, **{'name': 'Post-Workout Bottle', 'category': 'electrolyte', 'status': 'goal_met', 'amount_ml': 750, 'electrolyte_score': 5, 'daily_goal_ml': 2500, 'priority': 1, 'notes': 'After cycling'}),
    ]
    summary = HydrationLogAnalytics.summarize(items)
    assert summary["module"] == "hydration"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 1250
    assert isinstance(summary["status_breakdown"], dict)
    top = HydrationLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = HydrationLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = HydrationLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_hydration_exporters() -> None:
    items = [HydrationLog(id=1, **{'name': 'Morning Hydration', 'category': 'water', 'status': 'on_track', 'amount_ml': 500, 'electrolyte_score': 3, 'daily_goal_ml': 2500, 'priority': 2, 'notes': 'With lemon'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Morning Hydration' in json_text
    assert "# Hydration Tracker Export" in md_text
