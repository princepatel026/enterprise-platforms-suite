"""Analytics and exporter tests for Goal & Milestone Planner."""
from __future__ import annotations

from app.analytics.metrics.goals import GoalAnalytics
from app.domain.models.goals import Goal
from app.infrastructure.exporters.goals import export_csv, export_json, export_markdown


def test_goals_analytics_summary_and_buckets() -> None:
    items = [
        Goal(id=1, **{'name': 'Launch NexusOS v1', 'category': 'career', 'status': 'in_progress', 'milestones_done': 3, 'confidence_score': 5, 'milestones_total': 5, 'priority': 1, 'notes': 'Complete core modules'}),
        Goal(id=2, **{'name': 'Run Half Marathon', 'category': 'fitness', 'status': 'planned', 'milestones_done': 1, 'confidence_score': 4, 'milestones_total': 6, 'priority': 2, 'notes': '12-week plan'}),
    ]
    summary = GoalAnalytics.summarize(items)
    assert summary["module"] == "goals"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 4
    assert isinstance(summary["status_breakdown"], dict)
    top = GoalAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = GoalAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = GoalAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_goals_exporters() -> None:
    items = [Goal(id=1, **{'name': 'Launch NexusOS v1', 'category': 'career', 'status': 'in_progress', 'milestones_done': 3, 'confidence_score': 5, 'milestones_total': 5, 'priority': 1, 'notes': 'Complete core modules'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Launch NexusOS v1' in json_text
    assert "# Goal & Milestone Planner Export" in md_text
