"""Application service tests for Vaccinations."""
from __future__ import annotations

import pytest

from app.application.schemas.vaccinations import (
    VaccineRecordBulkCreate,
    VaccineRecordCreate,
    VaccineRecordUpdate,
)
from app.application.services.vaccinations import VaccineRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.vaccinations import SQLiteVaccineRecordRepository


def _make_service(tmp_path) -> tuple[VaccineRecordService, EventBus]:
    repo = SQLiteVaccineRecordRepository(DatabaseManager(tmp_path / "vaccinations_svc.db"))
    bus = EventBus()
    return VaccineRecordService(repo=repo, event_bus=bus), bus


def test_vaccinations_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(VaccineRecordCreate(**{'name': 'Vaccinations Record Alpha', 'category': 'preventive', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Vaccinations.'}))
    assert created.id is not None
    updated = svc.update(created.id, VaccineRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_vaccinations_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(VaccineRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        VaccineRecordBulkCreate(items=[VaccineRecordCreate(**{'name': 'Vaccinations Record Alpha', 'category': 'preventive', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Vaccinations.'}), VaccineRecordCreate(**{'name': 'Vaccinations Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Vaccinations.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
