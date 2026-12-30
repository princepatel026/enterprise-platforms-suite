"""Domain unit tests for Daily Journal."""
from __future__ import annotations

import pytest

from app.domain.models.journal import ALLOWED_STATUSES, JournalEntry


def test_journal_defaults() -> None:
    item = JournalEntry(name="Sample JournalEntry")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.word_count == 0


def test_journal_progress_and_target() -> None:
    item = JournalEntry(**{'name': 'Sprint Kickoff Reflection', 'category': 'work', 'status': 'published', 'word_count': 420, 'mood_score': 5, 'target_words': 300, 'priority': 2, 'notes': 'Clear milestones ahead'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_journal_status_transition() -> None:
    item = JournalEntry(**{'name': 'Sprint Kickoff Reflection', 'category': 'work', 'status': 'published', 'word_count': 420, 'mood_score': 5, 'target_words': 300, 'priority': 2, 'notes': 'Clear milestones ahead'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_journal_advance_metric_and_clamp() -> None:
    item = JournalEntry(name="Metric Check", word_count=5, target_words=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_journal_tags_and_serialization() -> None:
    item = JournalEntry(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
