"""Application service tests for Assignments."""
from __future__ import annotations

import pytest

from app.application.schemas.assignments import (
    AssignmentBulkCreate,
    AssignmentCreate,
    AssignmentUpdate,
)
from app.application.services.assignments import AssignmentService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.assignments import SQLiteAssignmentRepository


def _make_service(tmp_path) -> tuple[AssignmentService, EventBus]:
    repo = SQLiteAssignmentRepository(DatabaseManager(tmp_path / "assignments_svc.db"))
    bus = EventBus()
    return AssignmentService(repo=repo, event_bus=bus), bus


def test_assignments_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(AssignmentCreate(**{'name': 'Assignments Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Assignments.'}))
    assert created.id is not None
    updated = svc.update(created.id, AssignmentUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_assignments_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(AssignmentCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        AssignmentBulkCreate(items=[AssignmentCreate(**{'name': 'Assignments Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Assignments.'}), AssignmentCreate(**{'name': 'Assignments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Assignments.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
