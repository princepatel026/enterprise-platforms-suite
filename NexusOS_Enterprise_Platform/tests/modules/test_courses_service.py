"""Application service tests for Course Progress Tracker."""
from __future__ import annotations

import pytest

from app.application.schemas.courses import (
    CourseRecordBulkCreate,
    CourseRecordCreate,
    CourseRecordUpdate,
)
from app.application.services.courses import CourseRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.courses import SQLiteCourseRecordRepository


def _make_service(tmp_path) -> tuple[CourseRecordService, EventBus]:
    repo = SQLiteCourseRecordRepository(DatabaseManager(tmp_path / "courses_svc.db"))
    bus = EventBus()
    return CourseRecordService(repo=repo, event_bus=bus), bus


def test_courses_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CourseRecordCreate(**{'name': 'System Design Fundamentals', 'category': 'architecture', 'status': 'in_progress', 'lessons_done': 12, 'hours_spent': 14, 'lessons_total': 20, 'priority': 1, 'notes': 'Distributed caching'}))
    assert created.id is not None
    updated = svc.update(created.id, CourseRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.lessons_done == created.lessons_done + 5
    svc.transition_status(created.id, 'paused')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_courses_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CourseRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CourseRecordBulkCreate(items=[CourseRecordCreate(**{'name': 'System Design Fundamentals', 'category': 'architecture', 'status': 'in_progress', 'lessons_done': 12, 'hours_spent': 14, 'lessons_total': 20, 'priority': 1, 'notes': 'Distributed caching'}), CourseRecordCreate(**{'name': 'Advanced SQL Tuning', 'category': 'database', 'status': 'enrolled', 'lessons_done': 2, 'hours_spent': 2, 'lessons_total': 15, 'priority': 3, 'notes': 'Indexes and query plans'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
