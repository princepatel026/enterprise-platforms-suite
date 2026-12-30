"""Application service tests for Workout Logger."""
from __future__ import annotations

import pytest

from app.application.schemas.workouts import (
    WorkoutLogBulkCreate,
    WorkoutLogCreate,
    WorkoutLogUpdate,
)
from app.application.services.workouts import WorkoutLogService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.workouts import SQLiteWorkoutLogRepository


def _make_service(tmp_path) -> tuple[WorkoutLogService, EventBus]:
    repo = SQLiteWorkoutLogRepository(DatabaseManager(tmp_path / "workouts_svc.db"))
    bus = EventBus()
    return WorkoutLogService(repo=repo, event_bus=bus), bus


def test_workouts_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(WorkoutLogCreate(**{'name': 'Upper Body Strength', 'category': 'strength', 'status': 'completed', 'volume_kg': 2400, 'sets_completed': 16, 'target_volume_kg': 2000, 'priority': 2, 'notes': 'Progressive overload'}))
    assert created.id is not None
    updated = svc.update(created.id, WorkoutLogUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.volume_kg == created.volume_kg + 5
    svc.transition_status(created.id, 'pr_day')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_workouts_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(WorkoutLogCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        WorkoutLogBulkCreate(items=[WorkoutLogCreate(**{'name': 'Upper Body Strength', 'category': 'strength', 'status': 'completed', 'volume_kg': 2400, 'sets_completed': 16, 'target_volume_kg': 2000, 'priority': 2, 'notes': 'Progressive overload'}), WorkoutLogCreate(**{'name': 'Zone 2 Cardio', 'category': 'cardio', 'status': 'pr_day', 'volume_kg': 600, 'sets_completed': 1, 'target_volume_kg': 500, 'priority': 3, 'notes': '45m steady pace'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
