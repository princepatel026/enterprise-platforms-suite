"""Application service tests for Appointments."""
from __future__ import annotations

import pytest

from app.application.schemas.appointments import (
    AppointmentBulkCreate,
    AppointmentCreate,
    AppointmentUpdate,
)
from app.application.services.appointments import AppointmentService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.appointments import SQLiteAppointmentRepository


def _make_service(tmp_path) -> tuple[AppointmentService, EventBus]:
    repo = SQLiteAppointmentRepository(DatabaseManager(tmp_path / "appointments_svc.db"))
    bus = EventBus()
    return AppointmentService(repo=repo, event_bus=bus), bus


def test_appointments_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(AppointmentCreate(**{'name': 'Appointments Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Appointments.'}))
    assert created.id is not None
    updated = svc.update(created.id, AppointmentUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_appointments_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(AppointmentCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        AppointmentBulkCreate(items=[AppointmentCreate(**{'name': 'Appointments Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Appointments.'}), AppointmentCreate(**{'name': 'Appointments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Appointments.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
