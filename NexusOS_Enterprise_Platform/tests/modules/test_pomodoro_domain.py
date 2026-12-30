"""Domain unit tests for Pomodoro Focus Sessions."""
from __future__ import annotations

import pytest

from app.domain.models.pomodoro import ALLOWED_STATUSES, FocusSession


def test_pomodoro_defaults() -> None:
    item = FocusSession(name="Sample FocusSession")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.duration_minutes == 0


def test_pomodoro_progress_and_target() -> None:
    item = FocusSession(**{'name': 'API Architecture', 'category': 'deep_work', 'status': 'completed', 'duration_minutes': 25, 'interruptions': 0, 'target_minutes': 25, 'priority': 1, 'notes': 'Designed domain ports'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_pomodoro_status_transition() -> None:
    item = FocusSession(**{'name': 'API Architecture', 'category': 'deep_work', 'status': 'completed', 'duration_minutes': 25, 'interruptions': 0, 'target_minutes': 25, 'priority': 1, 'notes': 'Designed domain ports'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_pomodoro_advance_metric_and_clamp() -> None:
    item = FocusSession(name="Metric Check", duration_minutes=5, target_minutes=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_pomodoro_tags_and_serialization() -> None:
    item = FocusSession(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
