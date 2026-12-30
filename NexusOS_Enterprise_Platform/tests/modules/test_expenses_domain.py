"""Domain unit tests for Expense Tracker."""
from __future__ import annotations

import pytest

from app.domain.models.expenses import ALLOWED_STATUSES, Expense


def test_expenses_defaults() -> None:
    item = Expense(name="Sample Expense")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.amount_cents == 0


def test_expenses_progress_and_target() -> None:
    item = Expense(**{'name': 'Cloud Hosting Invoice', 'category': 'infrastructure', 'status': 'approved', 'amount_cents': 4900, 'tax_percent': 18, 'budget_cents': 20000, 'priority': 2, 'notes': 'Monthly compute'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_expenses_status_transition() -> None:
    item = Expense(**{'name': 'Cloud Hosting Invoice', 'category': 'infrastructure', 'status': 'approved', 'amount_cents': 4900, 'tax_percent': 18, 'budget_cents': 20000, 'priority': 2, 'notes': 'Monthly compute'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_expenses_advance_metric_and_clamp() -> None:
    item = Expense(name="Metric Check", amount_cents=5, budget_cents=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_expenses_tags_and_serialization() -> None:
    item = Expense(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
