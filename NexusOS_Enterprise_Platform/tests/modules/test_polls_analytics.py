"""Analytics and exporter tests for Poll & Voting Tracker."""
from __future__ import annotations

from app.analytics.metrics.polls import PollRecordAnalytics
from app.domain.models.polls import PollRecord
from app.infrastructure.exporters.polls import export_csv, export_json, export_markdown


def test_polls_analytics_summary_and_buckets() -> None:
    items = [
        PollRecord(id=1, **{'name': 'Sprint Retro Topic Vote', 'category': 'team', 'status': 'open', 'votes_cast': 14, 'options_count': 4, 'target_votes': 20, 'priority': 2, 'notes': 'Closes Friday'}),
        PollRecord(id=2, **{'name': 'Office Lunch Choice', 'category': 'social', 'status': 'closed', 'votes_cast': 18, 'options_count': 3, 'target_votes': 15, 'priority': 4, 'notes': 'Winner: Thai'}),
    ]
    summary = PollRecordAnalytics.summarize(items)
    assert summary["module"] == "polls"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 32
    assert isinstance(summary["status_breakdown"], dict)
    top = PollRecordAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = PollRecordAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = PollRecordAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_polls_exporters() -> None:
    items = [PollRecord(id=1, **{'name': 'Sprint Retro Topic Vote', 'category': 'team', 'status': 'open', 'votes_cast': 14, 'options_count': 4, 'target_votes': 20, 'priority': 2, 'notes': 'Closes Friday'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Sprint Retro Topic Vote' in json_text
    assert "# Poll & Voting Tracker Export" in md_text
