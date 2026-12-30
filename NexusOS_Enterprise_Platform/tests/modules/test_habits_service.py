"""Application service tests for Habit Tracker."""
from __future__ import annotations

import pytest

from app.application.schemas.habits import (
    HabitBulkCreate,
    HabitCreate,
    HabitUpdate,
)
from app.application.services.habits import HabitService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.habits import SQLiteHabitRepository


def _make_service(tmp_path) -> tuple[HabitService, EventBus]:
    repo = SQLiteHabitRepository(DatabaseManager(tmp_path / "habits_svc.db"))
    bus = EventBus()
    return HabitService(repo=repo, event_bus=bus), bus


def test_habits_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(HabitCreate(**{'name': 'Morning Run', 'category': 'health', 'status': 'active', 'streak': 7, 'best_streak': 14, 'target_per_week': 5, 'priority': 2, 'notes': '5km outdoor jog'}))
    assert created.id is not None
    updated = svc.update(created.id, HabitUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.streak == created.streak + 5
    svc.transition_status(created.id, 'archived')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_habits_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(HabitCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        HabitBulkCreate(items=[HabitCreate(**{'name': 'Morning Run', 'category': 'health', 'status': 'active', 'streak': 7, 'best_streak': 14, 'target_per_week': 5, 'priority': 2, 'notes': '5km outdoor jog'}), HabitCreate(**{'name': 'Read 20 Pages', 'category': 'learning', 'status': 'paused', 'streak': 3, 'best_streak': 9, 'target_per_week': 6, 'priority': 3, 'notes': 'Non-fiction before bed'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
