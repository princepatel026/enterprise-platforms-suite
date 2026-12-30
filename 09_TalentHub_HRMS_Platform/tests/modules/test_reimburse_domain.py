"""Domain unit tests for Reimbursements."""
from __future__ import annotations

import pytest

from app.domain.models.reimburse import ALLOWED_STATUSES, ExpenseClaim


def test_reimburse_defaults() -> None:
    item = ExpenseClaim(name="Sample ExpenseClaim")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_reimburse_progress_and_target() -> None:
    item = ExpenseClaim(**{'name': 'Reimbursements Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Reimbursements.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_reimburse_status_transition() -> None:
    item = ExpenseClaim(**{'name': 'Reimbursements Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Reimbursements.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_reimburse_advance_metric_and_clamp() -> None:
    item = ExpenseClaim(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_reimburse_tags_and_serialization() -> None:
    item = ExpenseClaim(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
