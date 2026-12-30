"""Domain unit tests for Route Stops."""
from __future__ import annotations

import pytest

from app.domain.models.stops import ALLOWED_STATUSES, RouteStop


def test_stops_defaults() -> None:
    item = RouteStop(name="Sample RouteStop")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_stops_progress_and_target() -> None:
    item = RouteStop(**{'name': 'Route Stops Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Route Stops.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_stops_status_transition() -> None:
    item = RouteStop(**{'name': 'Route Stops Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Route Stops.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_stops_advance_metric_and_clamp() -> None:
    item = RouteStop(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_stops_tags_and_serialization() -> None:
    item = RouteStop(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
