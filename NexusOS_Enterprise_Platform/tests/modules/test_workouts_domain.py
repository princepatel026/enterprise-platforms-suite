"""Domain unit tests for Workout Logger."""
from __future__ import annotations

import pytest

from app.domain.models.workouts import ALLOWED_STATUSES, WorkoutLog


def test_workouts_defaults() -> None:
    item = WorkoutLog(name="Sample WorkoutLog")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.volume_kg == 0


def test_workouts_progress_and_target() -> None:
    item = WorkoutLog(**{'name': 'Upper Body Strength', 'category': 'strength', 'status': 'completed', 'volume_kg': 2400, 'sets_completed': 16, 'target_volume_kg': 2000, 'priority': 2, 'notes': 'Progressive overload'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_workouts_status_transition() -> None:
    item = WorkoutLog(**{'name': 'Upper Body Strength', 'category': 'strength', 'status': 'completed', 'volume_kg': 2400, 'sets_completed': 16, 'target_volume_kg': 2000, 'priority': 2, 'notes': 'Progressive overload'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_workouts_advance_metric_and_clamp() -> None:
    item = WorkoutLog(name="Metric Check", volume_kg=5, target_volume_kg=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_workouts_tags_and_serialization() -> None:
    item = WorkoutLog(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
