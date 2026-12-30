"""Domain unit tests for Recipe Manager."""
from __future__ import annotations

import pytest

from app.domain.models.recipes import ALLOWED_STATUSES, RecipeItem


def test_recipes_defaults() -> None:
    item = RecipeItem(name="Sample RecipeItem")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.times_cooked == 0


def test_recipes_progress_and_target() -> None:
    item = RecipeItem(**{'name': 'Lemon Herb Pasta', 'category': 'dinner', 'status': 'favorite', 'times_cooked': 11, 'servings': 4, 'prep_minutes': 25, 'priority': 2, 'notes': 'Quick weeknight meal'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_recipes_status_transition() -> None:
    item = RecipeItem(**{'name': 'Lemon Herb Pasta', 'category': 'dinner', 'status': 'favorite', 'times_cooked': 11, 'servings': 4, 'prep_minutes': 25, 'priority': 2, 'notes': 'Quick weeknight meal'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_recipes_advance_metric_and_clamp() -> None:
    item = RecipeItem(name="Metric Check", times_cooked=5, prep_minutes=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_recipes_tags_and_serialization() -> None:
    item = RecipeItem(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
