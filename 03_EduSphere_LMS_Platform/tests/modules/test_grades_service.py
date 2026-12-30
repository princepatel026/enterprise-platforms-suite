"""Application service tests for Grades."""
from __future__ import annotations

import pytest

from app.application.schemas.grades import (
    GradeRecordBulkCreate,
    GradeRecordCreate,
    GradeRecordUpdate,
)
from app.application.services.grades import GradeRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.grades import SQLiteGradeRecordRepository


def _make_service(tmp_path) -> tuple[GradeRecordService, EventBus]:
    repo = SQLiteGradeRecordRepository(DatabaseManager(tmp_path / "grades_svc.db"))
    bus = EventBus()
    return GradeRecordService(repo=repo, event_bus=bus), bus


def test_grades_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(GradeRecordCreate(**{'name': 'Grades Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Grades.'}))
    assert created.id is not None
    updated = svc.update(created.id, GradeRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_grades_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(GradeRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        GradeRecordBulkCreate(items=[GradeRecordCreate(**{'name': 'Grades Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Grades.'}), GradeRecordCreate(**{'name': 'Grades Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Grades.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
