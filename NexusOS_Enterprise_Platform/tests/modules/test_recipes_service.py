"""Application service tests for Recipe Manager."""
from __future__ import annotations

import pytest

from app.application.schemas.recipes import (
    RecipeItemBulkCreate,
    RecipeItemCreate,
    RecipeItemUpdate,
)
from app.application.services.recipes import RecipeItemService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.recipes import SQLiteRecipeItemRepository


def _make_service(tmp_path) -> tuple[RecipeItemService, EventBus]:
    repo = SQLiteRecipeItemRepository(DatabaseManager(tmp_path / "recipes_svc.db"))
    bus = EventBus()
    return RecipeItemService(repo=repo, event_bus=bus), bus


def test_recipes_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(RecipeItemCreate(**{'name': 'Lemon Herb Pasta', 'category': 'dinner', 'status': 'favorite', 'times_cooked': 11, 'servings': 4, 'prep_minutes': 25, 'priority': 2, 'notes': 'Quick weeknight meal'}))
    assert created.id is not None
    updated = svc.update(created.id, RecipeItemUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.times_cooked == created.times_cooked + 5
    svc.transition_status(created.id, 'retired')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_recipes_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(RecipeItemCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        RecipeItemBulkCreate(items=[RecipeItemCreate(**{'name': 'Lemon Herb Pasta', 'category': 'dinner', 'status': 'favorite', 'times_cooked': 11, 'servings': 4, 'prep_minutes': 25, 'priority': 2, 'notes': 'Quick weeknight meal'}), RecipeItemCreate(**{'name': 'Veggie Stir Fry', 'category': 'lunch', 'status': 'tested', 'times_cooked': 4, 'servings': 2, 'prep_minutes': 20, 'priority': 3, 'notes': 'High protein tofu'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
