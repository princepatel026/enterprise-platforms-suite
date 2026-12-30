"""Analytics and exporter tests for Kanban Task Board."""
from __future__ import annotations

from app.analytics.metrics.tasks import TaskItemAnalytics
from app.domain.models.tasks import TaskItem
from app.infrastructure.exporters.tasks import export_csv, export_json, export_markdown


def test_tasks_analytics_summary_and_buckets() -> None:
    items = [
        TaskItem(id=1, **{'name': 'Implement Event Bus', 'category': 'backend', 'status': 'done', 'story_points': 5, 'subtasks_done': 3, 'estimate_hours': 6, 'priority': 1, 'notes': 'Pub/sub internal bus'}),
        TaskItem(id=2, **{'name': 'Add Export Dialog', 'category': 'frontend', 'status': 'in_progress', 'story_points': 3, 'subtasks_done': 1, 'estimate_hours': 4, 'priority': 2, 'notes': 'CSV/JSON button'}),
    ]
    summary = TaskItemAnalytics.summarize(items)
    assert summary["module"] == "tasks"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 8
    assert isinstance(summary["status_breakdown"], dict)
    top = TaskItemAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TaskItemAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TaskItemAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_tasks_exporters() -> None:
    items = [TaskItem(id=1, **{'name': 'Implement Event Bus', 'category': 'backend', 'status': 'done', 'story_points': 5, 'subtasks_done': 3, 'estimate_hours': 6, 'priority': 1, 'notes': 'Pub/sub internal bus'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Implement Event Bus' in json_text
    assert "# Kanban Task Board Export" in md_text
