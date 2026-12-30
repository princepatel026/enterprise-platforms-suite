"""Application service tests for Departments."""
from __future__ import annotations

import pytest

from app.application.schemas.departments import (
    OrgDepartmentBulkCreate,
    OrgDepartmentCreate,
    OrgDepartmentUpdate,
)
from app.application.services.departments import OrgDepartmentService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.departments import SQLiteOrgDepartmentRepository


def _make_service(tmp_path) -> tuple[OrgDepartmentService, EventBus]:
    repo = SQLiteOrgDepartmentRepository(DatabaseManager(tmp_path / "departments_svc.db"))
    bus = EventBus()
    return OrgDepartmentService(repo=repo, event_bus=bus), bus


def test_departments_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(OrgDepartmentCreate(**{'name': 'Departments Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Departments.'}))
    assert created.id is not None
    updated = svc.update(created.id, OrgDepartmentUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_departments_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(OrgDepartmentCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        OrgDepartmentBulkCreate(items=[OrgDepartmentCreate(**{'name': 'Departments Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Departments.'}), OrgDepartmentCreate(**{'name': 'Departments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Departments.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
