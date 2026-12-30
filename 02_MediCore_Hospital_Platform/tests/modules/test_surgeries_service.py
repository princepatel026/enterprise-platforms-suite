"""Application service tests for Surgeries."""
from __future__ import annotations

import pytest

from app.application.schemas.surgeries import (
    SurgeryScheduleBulkCreate,
    SurgeryScheduleCreate,
    SurgeryScheduleUpdate,
)
from app.application.services.surgeries import SurgeryScheduleService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.surgeries import SQLiteSurgeryScheduleRepository


def _make_service(tmp_path) -> tuple[SurgeryScheduleService, EventBus]:
    repo = SQLiteSurgeryScheduleRepository(DatabaseManager(tmp_path / "surgeries_svc.db"))
    bus = EventBus()
    return SurgeryScheduleService(repo=repo, event_bus=bus), bus


def test_surgeries_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(SurgeryScheduleCreate(**{'name': 'Surgeries Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Surgeries.'}))
    assert created.id is not None
    updated = svc.update(created.id, SurgeryScheduleUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_surgeries_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(SurgeryScheduleCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        SurgeryScheduleBulkCreate(items=[SurgeryScheduleCreate(**{'name': 'Surgeries Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Surgeries.'}), SurgeryScheduleCreate(**{'name': 'Surgeries Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Surgeries.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
