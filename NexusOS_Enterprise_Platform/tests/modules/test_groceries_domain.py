"""Domain unit tests for Grocery List."""
from __future__ import annotations

import pytest

from app.domain.models.groceries import ALLOWED_STATUSES, GroceryItem


def test_groceries_defaults() -> None:
    item = GroceryItem(name="Sample GroceryItem")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.quantity == 0


def test_groceries_progress_and_target() -> None:
    item = GroceryItem(**{'name': 'Rolled Oats', 'category': 'pantry', 'status': 'needed', 'quantity': 1, 'est_cost_cents': 450, 'target_quantity': 2, 'priority': 2, 'notes': '1kg bag'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_groceries_status_transition() -> None:
    item = GroceryItem(**{'name': 'Rolled Oats', 'category': 'pantry', 'status': 'needed', 'quantity': 1, 'est_cost_cents': 450, 'target_quantity': 2, 'priority': 2, 'notes': '1kg bag'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_groceries_advance_metric_and_clamp() -> None:
    item = GroceryItem(name="Metric Check", quantity=5, target_quantity=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_groceries_tags_and_serialization() -> None:
    item = GroceryItem(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
