"""Domain unit tests for Sleep Logger."""
from __future__ import annotations

import pytest

from app.domain.models.sleep import ALLOWED_STATUSES, SleepLog


def test_sleep_defaults() -> None:
    item = SleepLog(name="Sample SleepLog")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.duration_minutes == 0


def test_sleep_progress_and_target() -> None:
    item = SleepLog(**{'name': 'Monday Night Sleep', 'category': 'night', 'status': 'rested', 'duration_minutes': 475, 'quality_score': 5, 'target_minutes': 480, 'priority': 1, 'notes': '23:00 to 06:55'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_sleep_status_transition() -> None:
    item = SleepLog(**{'name': 'Monday Night Sleep', 'category': 'night', 'status': 'rested', 'duration_minutes': 475, 'quality_score': 5, 'target_minutes': 480, 'priority': 1, 'notes': '23:00 to 06:55'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_sleep_advance_metric_and_clamp() -> None:
    item = SleepLog(name="Metric Check", duration_minutes=5, target_minutes=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_sleep_tags_and_serialization() -> None:
    item = SleepLog(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
