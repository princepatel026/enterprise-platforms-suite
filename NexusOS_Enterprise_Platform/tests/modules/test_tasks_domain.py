"""Domain unit tests for Kanban Task Board."""
from __future__ import annotations

import pytest

from app.domain.models.tasks import ALLOWED_STATUSES, TaskItem


def test_tasks_defaults() -> None:
    item = TaskItem(name="Sample TaskItem")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.story_points == 0


def test_tasks_progress_and_target() -> None:
    item = TaskItem(**{'name': 'Implement Event Bus', 'category': 'backend', 'status': 'done', 'story_points': 5, 'subtasks_done': 3, 'estimate_hours': 6, 'priority': 1, 'notes': 'Pub/sub internal bus'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_tasks_status_transition() -> None:
    item = TaskItem(**{'name': 'Implement Event Bus', 'category': 'backend', 'status': 'done', 'story_points': 5, 'subtasks_done': 3, 'estimate_hours': 6, 'priority': 1, 'notes': 'Pub/sub internal bus'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_tasks_advance_metric_and_clamp() -> None:
    item = TaskItem(name="Metric Check", story_points=5, estimate_hours=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_tasks_tags_and_serialization() -> None:
    item = TaskItem(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
