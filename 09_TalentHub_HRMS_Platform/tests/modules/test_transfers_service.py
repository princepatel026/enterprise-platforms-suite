"""Application service tests for Transfers."""
from __future__ import annotations

import pytest

from app.application.schemas.transfers import (
    RoleTransferBulkCreate,
    RoleTransferCreate,
    RoleTransferUpdate,
)
from app.application.services.transfers import RoleTransferService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.transfers import SQLiteRoleTransferRepository


def _make_service(tmp_path) -> tuple[RoleTransferService, EventBus]:
    repo = SQLiteRoleTransferRepository(DatabaseManager(tmp_path / "transfers_svc.db"))
    bus = EventBus()
    return RoleTransferService(repo=repo, event_bus=bus), bus


def test_transfers_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(RoleTransferCreate(**{'name': 'Transfers Record Alpha', 'category': 'lifecycle', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Transfers.'}))
    assert created.id is not None
    updated = svc.update(created.id, RoleTransferUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_transfers_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(RoleTransferCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        RoleTransferBulkCreate(items=[RoleTransferCreate(**{'name': 'Transfers Record Alpha', 'category': 'lifecycle', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Transfers.'}), RoleTransferCreate(**{'name': 'Transfers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Transfers.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
