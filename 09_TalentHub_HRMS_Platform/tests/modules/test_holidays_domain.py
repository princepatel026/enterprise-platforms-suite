"""Domain unit tests for Holiday Calendar."""
from __future__ import annotations

import pytest

from app.domain.models.holidays import ALLOWED_STATUSES, HolidayEntry


def test_holidays_defaults() -> None:
    item = HolidayEntry(name="Sample HolidayEntry")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_holidays_progress_and_target() -> None:
    item = HolidayEntry(**{'name': 'Holiday Calendar Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Holiday Calendar.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_holidays_status_transition() -> None:
    item = HolidayEntry(**{'name': 'Holiday Calendar Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Holiday Calendar.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_holidays_advance_metric_and_clamp() -> None:
    item = HolidayEntry(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_holidays_tags_and_serialization() -> None:
    item = HolidayEntry(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
