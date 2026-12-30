"""Domain unit tests for Goal & Milestone Planner."""
from __future__ import annotations

import pytest

from app.domain.models.goals import ALLOWED_STATUSES, Goal


def test_goals_defaults() -> None:
    item = Goal(name="Sample Goal")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.milestones_done == 0


def test_goals_progress_and_target() -> None:
    item = Goal(**{'name': 'Launch NexusOS v1', 'category': 'career', 'status': 'in_progress', 'milestones_done': 3, 'confidence_score': 5, 'milestones_total': 5, 'priority': 1, 'notes': 'Complete core modules'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_goals_status_transition() -> None:
    item = Goal(**{'name': 'Launch NexusOS v1', 'category': 'career', 'status': 'in_progress', 'milestones_done': 3, 'confidence_score': 5, 'milestones_total': 5, 'priority': 1, 'notes': 'Complete core modules'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_goals_advance_metric_and_clamp() -> None:
    item = Goal(name="Metric Check", milestones_done=5, milestones_total=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_goals_tags_and_serialization() -> None:
    item = Goal(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
