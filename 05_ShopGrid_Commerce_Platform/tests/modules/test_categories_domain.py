"""Domain unit tests for Categories."""
from __future__ import annotations

import pytest

from app.domain.models.categories import ALLOWED_STATUSES, CatalogCategory


def test_categories_defaults() -> None:
    item = CatalogCategory(name="Sample CatalogCategory")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_categories_progress_and_target() -> None:
    item = CatalogCategory(**{'name': 'Categories Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Categories.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_categories_status_transition() -> None:
    item = CatalogCategory(**{'name': 'Categories Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Categories.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_categories_advance_metric_and_clamp() -> None:
    item = CatalogCategory(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_categories_tags_and_serialization() -> None:
    item = CatalogCategory(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
