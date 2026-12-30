"""Domain unit tests for Project Portfolio."""
from __future__ import annotations

import pytest

from app.domain.models.projects import ALLOWED_STATUSES, ProjectRecord


def test_projects_defaults() -> None:
    item = ProjectRecord(name="Sample ProjectRecord")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.progress_pct == 0


def test_projects_progress_and_target() -> None:
    item = ProjectRecord(**{'name': 'NexusOS Core', 'category': 'platform', 'status': 'active', 'progress_pct': 80, 'team_size': 4, 'target_pct': 100, 'priority': 1, 'notes': 'Q4 flagship'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_projects_status_transition() -> None:
    item = ProjectRecord(**{'name': 'NexusOS Core', 'category': 'platform', 'status': 'active', 'progress_pct': 80, 'team_size': 4, 'target_pct': 100, 'priority': 1, 'notes': 'Q4 flagship'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_projects_advance_metric_and_clamp() -> None:
    item = ProjectRecord(name="Metric Check", progress_pct=5, target_pct=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_projects_tags_and_serialization() -> None:
    item = ProjectRecord(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
