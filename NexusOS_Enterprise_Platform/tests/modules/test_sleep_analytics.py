"""Analytics and exporter tests for Sleep Logger."""
from __future__ import annotations

from app.analytics.metrics.sleep import SleepLogAnalytics
from app.domain.models.sleep import SleepLog
from app.infrastructure.exporters.sleep import export_csv, export_json, export_markdown


def test_sleep_analytics_summary_and_buckets() -> None:
    items = [
        SleepLog(id=1, **{'name': 'Monday Night Sleep', 'category': 'night', 'status': 'rested', 'duration_minutes': 475, 'quality_score': 5, 'target_minutes': 480, 'priority': 1, 'notes': '23:00 to 06:55'}),
        SleepLog(id=2, **{'name': 'Short Nap', 'category': 'nap', 'status': 'recovery', 'duration_minutes': 30, 'quality_score': 4, 'target_minutes': 30, 'priority': 3, 'notes': 'Afternoon reset'}),
    ]
    summary = SleepLogAnalytics.summarize(items)
    assert summary["module"] == "sleep"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 505
    assert isinstance(summary["status_breakdown"], dict)
    top = SleepLogAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = SleepLogAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = SleepLogAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_sleep_exporters() -> None:
    items = [SleepLog(id=1, **{'name': 'Monday Night Sleep', 'category': 'night', 'status': 'rested', 'duration_minutes': 475, 'quality_score': 5, 'target_minutes': 480, 'priority': 1, 'notes': '23:00 to 06:55'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Monday Night Sleep' in json_text
    assert "# Sleep Logger Export" in md_text
