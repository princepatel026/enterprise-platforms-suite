"""Domain unit tests for Vaccinations."""
from __future__ import annotations

import pytest

from app.domain.models.vaccinations import ALLOWED_STATUSES, VaccineRecord


def test_vaccinations_defaults() -> None:
    item = VaccineRecord(name="Sample VaccineRecord")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_vaccinations_progress_and_target() -> None:
    item = VaccineRecord(**{'name': 'Vaccinations Record Alpha', 'category': 'preventive', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Vaccinations.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_vaccinations_status_transition() -> None:
    item = VaccineRecord(**{'name': 'Vaccinations Record Alpha', 'category': 'preventive', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Vaccinations.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_vaccinations_advance_metric_and_clamp() -> None:
    item = VaccineRecord(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_vaccinations_tags_and_serialization() -> None:
    item = VaccineRecord(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
