"""Analytics and exporter tests for Daily Journal."""
from __future__ import annotations

from app.analytics.metrics.journal import JournalEntryAnalytics
from app.domain.models.journal import JournalEntry
from app.infrastructure.exporters.journal import export_csv, export_json, export_markdown


def test_journal_analytics_summary_and_buckets() -> None:
    items = [
        JournalEntry(id=1, **{'name': 'Sprint Kickoff Reflection', 'category': 'work', 'status': 'published', 'word_count': 420, 'mood_score': 5, 'target_words': 300, 'priority': 2, 'notes': 'Clear milestones ahead'}),
        JournalEntry(id=2, **{'name': 'Weekend Notes', 'category': 'personal', 'status': 'draft', 'word_count': 180, 'mood_score': 4, 'target_words': 250, 'priority': 4, 'notes': 'Quiet afternoon'}),
    ]
    summary = JournalEntryAnalytics.summarize(items)
    assert summary["module"] == "journal"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 600
    assert isinstance(summary["status_breakdown"], dict)
    top = JournalEntryAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = JournalEntryAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = JournalEntryAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_journal_exporters() -> None:
    items = [JournalEntry(id=1, **{'name': 'Sprint Kickoff Reflection', 'category': 'work', 'status': 'published', 'word_count': 420, 'mood_score': 5, 'target_words': 300, 'priority': 2, 'notes': 'Clear milestones ahead'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Sprint Kickoff Reflection' in json_text
    assert "# Daily Journal Export" in md_text
