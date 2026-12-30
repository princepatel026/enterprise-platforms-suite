"""Domain unit tests for Poll & Voting Tracker."""
from __future__ import annotations

import pytest

from app.domain.models.polls import ALLOWED_STATUSES, PollRecord


def test_polls_defaults() -> None:
    item = PollRecord(name="Sample PollRecord")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.votes_cast == 0


def test_polls_progress_and_target() -> None:
    item = PollRecord(**{'name': 'Sprint Retro Topic Vote', 'category': 'team', 'status': 'open', 'votes_cast': 14, 'options_count': 4, 'target_votes': 20, 'priority': 2, 'notes': 'Closes Friday'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_polls_status_transition() -> None:
    item = PollRecord(**{'name': 'Sprint Retro Topic Vote', 'category': 'team', 'status': 'open', 'votes_cast': 14, 'options_count': 4, 'target_votes': 20, 'priority': 2, 'notes': 'Closes Friday'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_polls_advance_metric_and_clamp() -> None:
    item = PollRecord(name="Metric Check", votes_cast=5, target_votes=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_polls_tags_and_serialization() -> None:
    item = PollRecord(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
