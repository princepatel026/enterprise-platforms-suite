"""Analytics and exporter tests for Event RSVP Manager."""
from __future__ import annotations

from app.analytics.metrics.events import EventRecordAnalytics
from app.domain.models.events import EventRecord
from app.infrastructure.exporters.events import export_csv, export_json, export_markdown


def test_events_analytics_summary_and_buckets() -> None:
    items = [
        EventRecord(id=1, **{'name': 'Local Python Meetup', 'category': 'community', 'status': 'open', 'rsvp_count': 38, 'waitlist_count': 0, 'capacity': 50, 'priority': 1, 'notes': 'Lightning talks'}),
        EventRecord(id=2, **{'name': 'API Security Workshop', 'category': 'training', 'status': 'full', 'rsvp_count': 30, 'waitlist_count': 6, 'capacity': 30, 'priority': 2, 'notes': 'Hands-on lab'}),
    ]
    summary = EventRecordAnalytics.summarize(items)
    assert summary["module"] == "events"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 68
    assert isinstance(summary["status_breakdown"], dict)
    top = EventRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = EventRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = EventRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_events_exporters() -> None:
    items = [EventRecord(id=1, **{'name': 'Local Python Meetup', 'category': 'community', 'status': 'open', 'rsvp_count': 38, 'waitlist_count': 0, 'capacity': 50, 'priority': 1, 'notes': 'Lightning talks'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Local Python Meetup' in json_text
    assert "# Event RSVP Manager Export" in md_text
