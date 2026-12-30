"""Domain unit tests for Budget Planner."""
from __future__ import annotations

import pytest

from app.domain.models.budgets import ALLOWED_STATUSES, BudgetPlan


def test_budgets_defaults() -> None:
    item = BudgetPlan(name="Sample BudgetPlan")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.spent_cents == 0


def test_budgets_progress_and_target() -> None:
    item = BudgetPlan(**{'name': 'Groceries Monthly Budget', 'category': 'household', 'status': 'active', 'spent_cents': 28000, 'rollover_cents': 3000, 'limit_cents': 50000, 'priority': 2, 'notes': 'Monthly food cap'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_budgets_status_transition() -> None:
    item = BudgetPlan(**{'name': 'Groceries Monthly Budget', 'category': 'household', 'status': 'active', 'spent_cents': 28000, 'rollover_cents': 3000, 'limit_cents': 50000, 'priority': 2, 'notes': 'Monthly food cap'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_budgets_advance_metric_and_clamp() -> None:
    item = BudgetPlan(name="Metric Check", spent_cents=5, limit_cents=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_budgets_tags_and_serialization() -> None:
    item = BudgetPlan(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
