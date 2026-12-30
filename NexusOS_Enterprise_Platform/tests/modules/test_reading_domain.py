"""Domain unit tests for Reading Tracker."""
from __future__ import annotations

import pytest

from app.domain.models.reading import ALLOWED_STATUSES, BookRecord


def test_reading_defaults() -> None:
    item = BookRecord(name="Sample BookRecord")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.pages_read == 0


def test_reading_progress_and_target() -> None:
    item = BookRecord(**{'name': 'Designing Data-Intensive Apps', 'category': 'tech', 'status': 'reading', 'pages_read': 210, 'rating': 5, 'total_pages': 616, 'priority': 1, 'notes': 'Martin Kleppmann'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_reading_status_transition() -> None:
    item = BookRecord(**{'name': 'Designing Data-Intensive Apps', 'category': 'tech', 'status': 'reading', 'pages_read': 210, 'rating': 5, 'total_pages': 616, 'priority': 1, 'notes': 'Martin Kleppmann'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_reading_advance_metric_and_clamp() -> None:
    item = BookRecord(name="Metric Check", pages_read=5, total_pages=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_reading_tags_and_serialization() -> None:
    item = BookRecord(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
