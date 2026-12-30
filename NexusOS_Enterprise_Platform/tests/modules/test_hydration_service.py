"""Application service tests for Hydration Tracker."""
from __future__ import annotations

import pytest

from app.application.schemas.hydration import (
    HydrationLogBulkCreate,
    HydrationLogCreate,
    HydrationLogUpdate,
)
from app.application.services.hydration import HydrationLogService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.hydration import SQLiteHydrationLogRepository


def _make_service(tmp_path) -> tuple[HydrationLogService, EventBus]:
    repo = SQLiteHydrationLogRepository(DatabaseManager(tmp_path / "hydration_svc.db"))
    bus = EventBus()
    return HydrationLogService(repo=repo, event_bus=bus), bus


def test_hydration_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(HydrationLogCreate(**{'name': 'Morning Hydration', 'category': 'water', 'status': 'on_track', 'amount_ml': 500, 'electrolyte_score': 3, 'daily_goal_ml': 2500, 'priority': 2, 'notes': 'With lemon'}))
    assert created.id is not None
    updated = svc.update(created.id, HydrationLogUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.amount_ml == created.amount_ml + 5
    svc.transition_status(created.id, 'missed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_hydration_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(HydrationLogCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        HydrationLogBulkCreate(items=[HydrationLogCreate(**{'name': 'Morning Hydration', 'category': 'water', 'status': 'on_track', 'amount_ml': 500, 'electrolyte_score': 3, 'daily_goal_ml': 2500, 'priority': 2, 'notes': 'With lemon'}), HydrationLogCreate(**{'name': 'Post-Workout Bottle', 'category': 'electrolyte', 'status': 'goal_met', 'amount_ml': 750, 'electrolyte_score': 5, 'daily_goal_ml': 2500, 'priority': 1, 'notes': 'After cycling'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
