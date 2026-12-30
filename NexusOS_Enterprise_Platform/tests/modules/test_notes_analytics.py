"""Analytics and exporter tests for Knowledge Notes."""
from __future__ import annotations

from app.analytics.metrics.notes import NoteAnalytics
from app.domain.models.notes import Note
from app.infrastructure.exporters.notes import export_csv, export_json, export_markdown


def test_notes_analytics_summary_and_buckets() -> None:
    items = [
        Note(id=1, **{'name': 'Architecture Checklist', 'category': 'engineering', 'status': 'pinned', 'word_count': 240, 'revision_count': 3, 'target_words': 150, 'priority': 1, 'notes': 'Verify layer boundaries'}),
        Note(id=2, **{'name': 'Meeting Takeaways', 'category': 'team', 'status': 'active', 'word_count': 110, 'revision_count': 1, 'target_words': 100, 'priority': 3, 'notes': 'Weekly sync'}),
    ]
    summary = NoteAnalytics.summarize(items)
    assert summary["module"] == "notes"
    assert summary["total_items"] == 2
    assert summary["metric_total"] == 350
    assert isinstance(summary["status_breakdown"], dict)
    top = NoteAnalytics.top_performers(items, limit=1)
    assert len(top) == 1
    dist = NoteAnalytics.completion_distribution(items)
    assert sum(dist.values()) == 2
    totals = NoteAnalytics.group_metric_totals_by_category(items)
    assert len(totals) >= 1


def test_notes_exporters() -> None:
    items = [Note(id=1, **{'name': 'Architecture Checklist', 'category': 'engineering', 'status': 'pinned', 'word_count': 240, 'revision_count': 3, 'target_words': 150, 'priority': 1, 'notes': 'Verify layer boundaries'})]
    csv_text = export_csv(items)
    json_text = export_json(items)
    md_text = export_markdown(items)
    assert "name,category,status" in csv_text
    assert 'Architecture Checklist' in json_text
    assert "# Knowledge Notes Export" in md_text
