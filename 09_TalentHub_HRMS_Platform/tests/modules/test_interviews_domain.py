"""Domain unit tests for Interviews."""
from __future__ import annotations

import pytest

from app.domain.models.interviews import ALLOWED_STATUSES, InterviewRound


def test_interviews_defaults() -> None:
    item = InterviewRound(name="Sample InterviewRound")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_interviews_progress_and_target() -> None:
    item = InterviewRound(**{'name': 'Interviews Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Interviews.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_interviews_status_transition() -> None:
    item = InterviewRound(**{'name': 'Interviews Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Interviews.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_interviews_advance_metric_and_clamp() -> None:
    item = InterviewRound(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_interviews_tags_and_serialization() -> None:
    item = InterviewRound(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
