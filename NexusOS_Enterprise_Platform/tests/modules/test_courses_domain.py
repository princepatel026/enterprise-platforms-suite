"""Domain unit tests for Course Progress Tracker."""
from __future__ import annotations

import pytest

from app.domain.models.courses import ALLOWED_STATUSES, CourseRecord


def test_courses_defaults() -> None:
    item = CourseRecord(name="Sample CourseRecord")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.lessons_done == 0


def test_courses_progress_and_target() -> None:
    item = CourseRecord(**{'name': 'System Design Fundamentals', 'category': 'architecture', 'status': 'in_progress', 'lessons_done': 12, 'hours_spent': 14, 'lessons_total': 20, 'priority': 1, 'notes': 'Distributed caching'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_courses_status_transition() -> None:
    item = CourseRecord(**{'name': 'System Design Fundamentals', 'category': 'architecture', 'status': 'in_progress', 'lessons_done': 12, 'hours_spent': 14, 'lessons_total': 20, 'priority': 1, 'notes': 'Distributed caching'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_courses_advance_metric_and_clamp() -> None:
    item = CourseRecord(name="Metric Check", lessons_done=5, lessons_total=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_courses_tags_and_serialization() -> None:
    item = CourseRecord(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
