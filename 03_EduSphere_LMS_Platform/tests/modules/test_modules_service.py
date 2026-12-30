"""Application service tests for Lesson Modules."""
from __future__ import annotations

import pytest

from app.application.schemas.modules import (
    CourseModuleBulkCreate,
    CourseModuleCreate,
    CourseModuleUpdate,
)
from app.application.services.modules import CourseModuleService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.modules import SQLiteCourseModuleRepository


def _make_service(tmp_path) -> tuple[CourseModuleService, EventBus]:
    repo = SQLiteCourseModuleRepository(DatabaseManager(tmp_path / "modules_svc.db"))
    bus = EventBus()
    return CourseModuleService(repo=repo, event_bus=bus), bus


def test_modules_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CourseModuleCreate(**{'name': 'Lesson Modules Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Lesson Modules.'}))
    assert created.id is not None
    updated = svc.update(created.id, CourseModuleUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_modules_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CourseModuleCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CourseModuleBulkCreate(items=[CourseModuleCreate(**{'name': 'Lesson Modules Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Lesson Modules.'}), CourseModuleCreate(**{'name': 'Lesson Modules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Lesson Modules.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
