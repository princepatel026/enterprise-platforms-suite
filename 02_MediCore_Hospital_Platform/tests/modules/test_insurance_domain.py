"""Domain unit tests for Insurance Claims."""
from __future__ import annotations

import pytest

from app.domain.models.insurance import ALLOWED_STATUSES, InsuranceClaim


def test_insurance_defaults() -> None:
    item = InsuranceClaim(name="Sample InsuranceClaim")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_insurance_progress_and_target() -> None:
    item = InsuranceClaim(**{'name': 'Insurance Claims Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Insurance Claims.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_insurance_status_transition() -> None:
    item = InsuranceClaim(**{'name': 'Insurance Claims Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Insurance Claims.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_insurance_advance_metric_and_clamp() -> None:
    item = InsuranceClaim(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_insurance_tags_and_serialization() -> None:
    item = InsuranceClaim(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
