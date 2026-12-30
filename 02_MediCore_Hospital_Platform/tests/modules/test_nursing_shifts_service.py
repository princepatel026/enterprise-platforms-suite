"""Application service tests for Nursing Shifts."""
from __future__ import annotations

import pytest

from app.application.schemas.nursing_shifts import (
    NursingShiftBulkCreate,
    NursingShiftCreate,
    NursingShiftUpdate,
)
from app.application.services.nursing_shifts import NursingShiftService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.nursing_shifts import SQLiteNursingShiftRepository


def _make_service(tmp_path) -> tuple[NursingShiftService, EventBus]:
    repo = SQLiteNursingShiftRepository(DatabaseManager(tmp_path / "nursing_shifts_svc.db"))
    bus = EventBus()
    return NursingShiftService(repo=repo, event_bus=bus), bus


def test_nursing_shifts_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(NursingShiftCreate(**{'name': 'Nursing Shifts Record Alpha', 'category': 'staff', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Nursing Shifts.'}))
    assert created.id is not None
    updated = svc.update(created.id, NursingShiftUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_nursing_shifts_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(NursingShiftCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        NursingShiftBulkCreate(items=[NursingShiftCreate(**{'name': 'Nursing Shifts Record Alpha', 'category': 'staff', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Nursing Shifts.'}), NursingShiftCreate(**{'name': 'Nursing Shifts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Nursing Shifts.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
