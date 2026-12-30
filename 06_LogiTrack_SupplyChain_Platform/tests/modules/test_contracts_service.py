"""Application service tests for Contracts."""
from __future__ import annotations

import pytest

from app.application.schemas.contracts import (
    CarrierContractBulkCreate,
    CarrierContractCreate,
    CarrierContractUpdate,
)
from app.application.services.contracts import CarrierContractService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.contracts import SQLiteCarrierContractRepository


def _make_service(tmp_path) -> tuple[CarrierContractService, EventBus]:
    repo = SQLiteCarrierContractRepository(DatabaseManager(tmp_path / "contracts_svc.db"))
    bus = EventBus()
    return CarrierContractService(repo=repo, event_bus=bus), bus


def test_contracts_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CarrierContractCreate(**{'name': 'Contracts Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Contracts.'}))
    assert created.id is not None
    updated = svc.update(created.id, CarrierContractUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_contracts_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CarrierContractCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CarrierContractBulkCreate(items=[CarrierContractCreate(**{'name': 'Contracts Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Contracts.'}), CarrierContractCreate(**{'name': 'Contracts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Contracts.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
