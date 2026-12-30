"""Domain unit tests for Time Blocking Calendar."""
from __future__ import annotations

import pytest

from app.domain.models.calendar import ALLOWED_STATUSES, TimeBlock


def test_calendar_defaults() -> None:
    item = TimeBlock(name="Sample TimeBlock")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.duration_minutes == 0


def test_calendar_progress_and_target() -> None:
    item = TimeBlock(**{'name': 'Morning Deep Work', 'category': 'engineering', 'status': 'completed', 'duration_minutes': 120, 'focus_rating': 5, 'planned_minutes': 120, 'priority': 1, 'notes': '09:00-11:00'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_calendar_status_transition() -> None:
    item = TimeBlock(**{'name': 'Morning Deep Work', 'category': 'engineering', 'status': 'completed', 'duration_minutes': 120, 'focus_rating': 5, 'planned_minutes': 120, 'priority': 1, 'notes': '09:00-11:00'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_calendar_advance_metric_and_clamp() -> None:
    item = TimeBlock(name="Metric Check", duration_minutes=5, planned_minutes=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_calendar_tags_and_serialization() -> None:
    item = TimeBlock(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
