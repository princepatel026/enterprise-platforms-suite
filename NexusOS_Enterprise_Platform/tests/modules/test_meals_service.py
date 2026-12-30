"""Application service tests for Meal & Nutrition Log."""
from __future__ import annotations

import pytest

from app.application.schemas.meals import (
    MealLogBulkCreate,
    MealLogCreate,
    MealLogUpdate,
)
from app.application.services.meals import MealLogService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.meals import SQLiteMealLogRepository


def _make_service(tmp_path) -> tuple[MealLogService, EventBus]:
    repo = SQLiteMealLogRepository(DatabaseManager(tmp_path / "meals_svc.db"))
    bus = EventBus()
    return MealLogService(repo=repo, event_bus=bus), bus


def test_meals_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(MealLogCreate(**{'name': 'Grilled Chicken Bowl', 'category': 'lunch', 'status': 'balanced', 'calories': 580, 'protein_grams': 46, 'target_calories': 600, 'priority': 2, 'notes': 'Brown rice & greens'}))
    assert created.id is not None
    updated = svc.update(created.id, MealLogUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.calories == created.calories + 5
    svc.transition_status(created.id, 'cheat')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_meals_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(MealLogCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        MealLogBulkCreate(items=[MealLogCreate(**{'name': 'Grilled Chicken Bowl', 'category': 'lunch', 'status': 'balanced', 'calories': 580, 'protein_grams': 46, 'target_calories': 600, 'priority': 2, 'notes': 'Brown rice & greens'}), MealLogCreate(**{'name': 'Greek Yogurt Parfait', 'category': 'breakfast', 'status': 'logged', 'calories': 320, 'protein_grams': 24, 'target_calories': 400, 'priority': 3, 'notes': 'Berries and oats'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
