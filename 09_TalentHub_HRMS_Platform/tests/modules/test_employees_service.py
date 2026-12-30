"""Application service tests for Employees."""
from __future__ import annotations

import pytest

from app.application.schemas.employees import (
    EmployeeRecordBulkCreate,
    EmployeeRecordCreate,
    EmployeeRecordUpdate,
)
from app.application.services.employees import EmployeeRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.employees import SQLiteEmployeeRecordRepository


def _make_service(tmp_path) -> tuple[EmployeeRecordService, EventBus]:
    repo = SQLiteEmployeeRecordRepository(DatabaseManager(tmp_path / "employees_svc.db"))
    bus = EventBus()
    return EmployeeRecordService(repo=repo, event_bus=bus), bus


def test_employees_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(EmployeeRecordCreate(**{'name': 'Employees Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Employees.'}))
    assert created.id is not None
    updated = svc.update(created.id, EmployeeRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_employees_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(EmployeeRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        EmployeeRecordBulkCreate(items=[EmployeeRecordCreate(**{'name': 'Employees Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Employees.'}), EmployeeRecordCreate(**{'name': 'Employees Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Employees.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
