"""Domain unit tests for Inventory Registry."""
from __future__ import annotations

import pytest

from app.domain.models.inventory import ALLOWED_STATUSES, InventoryItem


def test_inventory_defaults() -> None:
    item = InventoryItem(name="Sample InventoryItem")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.quantity == 0


def test_inventory_progress_and_target() -> None:
    item = InventoryItem(**{'name': 'USB-C Docking Station', 'category': 'hardware', 'status': 'in_stock', 'quantity': 24, 'unit_cost_cents': 7900, 'reorder_level': 5, 'priority': 2, 'notes': 'Warehouse A'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_inventory_status_transition() -> None:
    item = InventoryItem(**{'name': 'USB-C Docking Station', 'category': 'hardware', 'status': 'in_stock', 'quantity': 24, 'unit_cost_cents': 7900, 'reorder_level': 5, 'priority': 2, 'notes': 'Warehouse A'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_inventory_advance_metric_and_clamp() -> None:
    item = InventoryItem(name="Metric Check", quantity=5, reorder_level=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_inventory_tags_and_serialization() -> None:
    item = InventoryItem(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
