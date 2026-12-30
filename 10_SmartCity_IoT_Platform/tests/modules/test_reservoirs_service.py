"""Application service tests for Reservoirs."""
from __future__ import annotations

import pytest

from app.application.schemas.reservoirs import (
    ReservoirLevelBulkCreate,
    ReservoirLevelCreate,
    ReservoirLevelUpdate,
)
from app.application.services.reservoirs import ReservoirLevelService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.reservoirs import SQLiteReservoirLevelRepository


def _make_service(tmp_path) -> tuple[ReservoirLevelService, EventBus]:
    repo = SQLiteReservoirLevelRepository(DatabaseManager(tmp_path / "reservoirs_svc.db"))
    bus = EventBus()
    return ReservoirLevelService(repo=repo, event_bus=bus), bus


def test_reservoirs_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ReservoirLevelCreate(**{'name': 'Reservoirs Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Reservoirs.'}))
    assert created.id is not None
    updated = svc.update(created.id, ReservoirLevelUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_reservoirs_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ReservoirLevelCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ReservoirLevelBulkCreate(items=[ReservoirLevelCreate(**{'name': 'Reservoirs Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Reservoirs.'}), ReservoirLevelCreate(**{'name': 'Reservoirs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Reservoirs.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
