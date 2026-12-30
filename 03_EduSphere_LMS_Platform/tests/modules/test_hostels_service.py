"""Application service tests for Hostel Rooms."""
from __future__ import annotations

import pytest

from app.application.schemas.hostels import (
    HostelRoomBulkCreate,
    HostelRoomCreate,
    HostelRoomUpdate,
)
from app.application.services.hostels import HostelRoomService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.hostels import SQLiteHostelRoomRepository


def _make_service(tmp_path) -> tuple[HostelRoomService, EventBus]:
    repo = SQLiteHostelRoomRepository(DatabaseManager(tmp_path / "hostels_svc.db"))
    bus = EventBus()
    return HostelRoomService(repo=repo, event_bus=bus), bus


def test_hostels_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(HostelRoomCreate(**{'name': 'Hostel Rooms Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Hostel Rooms.'}))
    assert created.id is not None
    updated = svc.update(created.id, HostelRoomUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_hostels_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(HostelRoomCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        HostelRoomBulkCreate(items=[HostelRoomCreate(**{'name': 'Hostel Rooms Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Hostel Rooms.'}), HostelRoomCreate(**{'name': 'Hostel Rooms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Hostel Rooms.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
