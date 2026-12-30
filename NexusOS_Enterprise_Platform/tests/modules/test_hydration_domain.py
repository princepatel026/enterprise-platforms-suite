"""Domain unit tests for Hydration Tracker."""
from __future__ import annotations

import pytest

from app.domain.models.hydration import ALLOWED_STATUSES, HydrationLog


def test_hydration_defaults() -> None:
    item = HydrationLog(name="Sample HydrationLog")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.amount_ml == 0


def test_hydration_progress_and_target() -> None:
    item = HydrationLog(**{'name': 'Morning Hydration', 'category': 'water', 'status': 'on_track', 'amount_ml': 500, 'electrolyte_score': 3, 'daily_goal_ml': 2500, 'priority': 2, 'notes': 'With lemon'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_hydration_status_transition() -> None:
    item = HydrationLog(**{'name': 'Morning Hydration', 'category': 'water', 'status': 'on_track', 'amount_ml': 500, 'electrolyte_score': 3, 'daily_goal_ml': 2500, 'priority': 2, 'notes': 'With lemon'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_hydration_advance_metric_and_clamp() -> None:
    item = HydrationLog(name="Metric Check", amount_ml=5, daily_goal_ml=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_hydration_tags_and_serialization() -> None:
    item = HydrationLog(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
