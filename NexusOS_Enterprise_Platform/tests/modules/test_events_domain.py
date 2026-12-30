"""Domain unit tests for Event RSVP Manager."""
from __future__ import annotations

import pytest

from app.domain.models.events import ALLOWED_STATUSES, EventRecord


def test_events_defaults() -> None:
    item = EventRecord(name="Sample EventRecord")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.rsvp_count == 0


def test_events_progress_and_target() -> None:
    item = EventRecord(**{'name': 'Local Python Meetup', 'category': 'community', 'status': 'open', 'rsvp_count': 38, 'waitlist_count': 0, 'capacity': 50, 'priority': 1, 'notes': 'Lightning talks'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_events_status_transition() -> None:
    item = EventRecord(**{'name': 'Local Python Meetup', 'category': 'community', 'status': 'open', 'rsvp_count': 38, 'waitlist_count': 0, 'capacity': 50, 'priority': 1, 'notes': 'Lightning talks'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_events_advance_metric_and_clamp() -> None:
    item = EventRecord(name="Metric Check", rsvp_count=5, capacity=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_events_tags_and_serialization() -> None:
    item = EventRecord(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
