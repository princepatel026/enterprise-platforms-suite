"""Analytics and exporter tests for Pomodoro Focus Sessions."""
from __future__ import annotations

from app.analytics.metrics.pomodoro import FocusSessionAnalytics
from app.domain.models.pomodoro import FocusSession
from app.infrastructure.exporters.pomodoro import export_csv, export_json, export_markdown


def test_pomodoro_analytics_summary_and_buckets() -> None:
    items = [
        FocusSession(id=1, **{'name': 'API Architecture', 'category': 'deep_work', 'status': 'completed', 'duration_minutes': 25, 'interruptions': 0, 'target_minutes': 25, 'priority': 1, 'notes': 'Designed domain ports'}),
        FocusSession(id=2, **{'name': 'Code Review', 'category': 'review', 'status': 'planned', 'duration_minutes': 15, 'interruptions': 1, 'target_minutes': 20, 'priority': 3, 'notes': 'PR batch #42'}),
    ]
    summary = FocusSessionAnalytics.summarize(items)
    assert summary["module"] == "pomodoro"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 40
    assert isinstance(summary["status_breakdown"], dict)
    top = FocusSessionAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = FocusSessionAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = FocusSessionAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_pomodoro_exporters() -> None:
    items = [FocusSession(id=1, **{'name': 'API Architecture', 'category': 'deep_work', 'status': 'completed', 'duration_minutes': 25, 'interruptions': 0, 'target_minutes': 25, 'priority': 1, 'notes': 'Designed domain ports'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'API Architecture' in json_text
    assert "# Pomodoro Focus Sessions Export" in md_text
