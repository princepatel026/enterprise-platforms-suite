"""Analytics and exporter tests for Time Blocking Calendar."""
from __future__ import annotations

from app.analytics.metrics.calendar import TimeBlockAnalytics
from app.domain.models.calendar import TimeBlock
from app.infrastructure.exporters.calendar import export_csv, export_json, export_markdown


def test_calendar_analytics_summary_and_buckets() -> None:
    items = [
        TimeBlock(id=1, **{'name': 'Morning Deep Work', 'category': 'engineering', 'status': 'completed', 'duration_minutes': 120, 'focus_rating': 5, 'planned_minutes': 120, 'priority': 1, 'notes': '09:00-11:00'}),
        TimeBlock(id=2, **{'name': 'Team Standup', 'category': 'meeting', 'status': 'scheduled', 'duration_minutes': 30, 'focus_rating': 4, 'planned_minutes': 30, 'priority': 2, 'notes': '11:15-11:45'}),
    ]
    summary = TimeBlockAnalytics.summarize(items)
    assert summary["module"] == "calendar"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 150
    assert isinstance(summary["status_breakdown"], dict)
    top = TimeBlockAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = TimeBlockAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = TimeBlockAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_calendar_exporters() -> None:
    items = [TimeBlock(id=1, **{'name': 'Morning Deep Work', 'category': 'engineering', 'status': 'completed', 'duration_minutes': 120, 'focus_rating': 5, 'planned_minutes': 120, 'priority': 1, 'notes': '09:00-11:00'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Morning Deep Work' in json_text
    assert "# Time Blocking Calendar Export" in md_text
