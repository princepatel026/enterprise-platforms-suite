"""Domain unit tests for Fleet Vehicles."""
from __future__ import annotations

import pytest

from app.domain.models.vehicles import ALLOWED_STATUSES, FleetVehicle


def test_vehicles_defaults() -> None:
    item = FleetVehicle(name="Sample FleetVehicle")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_vehicles_progress_and_target() -> None:
    item = FleetVehicle(**{'name': 'Fleet Vehicles Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Fleet Vehicles.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_vehicles_status_transition() -> None:
    item = FleetVehicle(**{'name': 'Fleet Vehicles Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Fleet Vehicles.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_vehicles_advance_metric_and_clamp() -> None:
    item = FleetVehicle(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_vehicles_tags_and_serialization() -> None:
    item = FleetVehicle(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
