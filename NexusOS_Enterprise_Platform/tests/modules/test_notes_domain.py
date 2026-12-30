"""Domain unit tests for Knowledge Notes."""
from __future__ import annotations

import pytest

from app.domain.models.notes import ALLOWED_STATUSES, Note


def test_notes_defaults() -> None:
    item = Note(name="Sample Note")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.word_count == 0


def test_notes_progress_and_target() -> None:
    item = Note(**{'name': 'Architecture Checklist', 'category': 'engineering', 'status': 'pinned', 'word_count': 240, 'revision_count': 3, 'target_words': 150, 'priority': 1, 'notes': 'Verify layer boundaries'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_notes_status_transition() -> None:
    item = Note(**{'name': 'Architecture Checklist', 'category': 'engineering', 'status': 'pinned', 'word_count': 240, 'revision_count': 3, 'target_words': 150, 'priority': 1, 'notes': 'Verify layer boundaries'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_notes_advance_metric_and_clamp() -> None:
    item = Note(name="Metric Check", word_count=5, target_words=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_notes_tags_and_serialization() -> None:
    item = Note(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
