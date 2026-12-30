"""Domain unit tests for L&D Courses."""
from __future__ import annotations

import pytest

from app.domain.models.trainings import ALLOWED_STATUSES, TrainingCourse


def test_trainings_defaults() -> None:
    item = TrainingCourse(name="Sample TrainingCourse")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_trainings_progress_and_target() -> None:
    item = TrainingCourse(**{'name': 'L&D Courses Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for L&D Courses.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_trainings_status_transition() -> None:
    item = TrainingCourse(**{'name': 'L&D Courses Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for L&D Courses.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_trainings_advance_metric_and_clamp() -> None:
    item = TrainingCourse(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_trainings_tags_and_serialization() -> None:
    item = TrainingCourse(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
