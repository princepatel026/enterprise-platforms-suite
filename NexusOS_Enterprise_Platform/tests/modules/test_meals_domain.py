"""Domain unit tests for Meal & Nutrition Log."""
from __future__ import annotations

import pytest

from app.domain.models.meals import ALLOWED_STATUSES, MealLog


def test_meals_defaults() -> None:
    item = MealLog(name="Sample MealLog")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.calories == 0


def test_meals_progress_and_target() -> None:
    item = MealLog(**{'name': 'Grilled Chicken Bowl', 'category': 'lunch', 'status': 'balanced', 'calories': 580, 'protein_grams': 46, 'target_calories': 600, 'priority': 2, 'notes': 'Brown rice & greens'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_meals_status_transition() -> None:
    item = MealLog(**{'name': 'Grilled Chicken Bowl', 'category': 'lunch', 'status': 'balanced', 'calories': 580, 'protein_grams': 46, 'target_calories': 600, 'priority': 2, 'notes': 'Brown rice & greens'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_meals_advance_metric_and_clamp() -> None:
    item = MealLog(name="Metric Check", calories=5, target_calories=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_meals_tags_and_serialization() -> None:
    item = MealLog(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
