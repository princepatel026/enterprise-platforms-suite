"""Application service tests for Enrollments."""
from __future__ import annotations

import pytest

from app.application.schemas.enrollments import (
    EnrollmentBulkCreate,
    EnrollmentCreate,
    EnrollmentUpdate,
)
from app.application.services.enrollments import EnrollmentService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.enrollments import SQLiteEnrollmentRepository


def _make_service(tmp_path) -> tuple[EnrollmentService, EventBus]:
    repo = SQLiteEnrollmentRepository(DatabaseManager(tmp_path / "enrollments_svc.db"))
    bus = EventBus()
    return EnrollmentService(repo=repo, event_bus=bus), bus


def test_enrollments_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(EnrollmentCreate(**{'name': 'Enrollments Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Enrollments.'}))
    assert created.id is not None
    updated = svc.update(created.id, EnrollmentUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_enrollments_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(EnrollmentCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        EnrollmentBulkCreate(items=[EnrollmentCreate(**{'name': 'Enrollments Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Enrollments.'}), EnrollmentCreate(**{'name': 'Enrollments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Enrollments.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
