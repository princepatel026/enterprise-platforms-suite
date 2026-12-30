"""Application service tests for Sterilization."""
from __future__ import annotations

import pytest

from app.application.schemas.sterilization import (
    SterileBatchBulkCreate,
    SterileBatchCreate,
    SterileBatchUpdate,
)
from app.application.services.sterilization import SterileBatchService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.sterilization import SQLiteSterileBatchRepository


def _make_service(tmp_path) -> tuple[SterileBatchService, EventBus]:
    repo = SQLiteSterileBatchRepository(DatabaseManager(tmp_path / "sterilization_svc.db"))
    bus = EventBus()
    return SterileBatchService(repo=repo, event_bus=bus), bus


def test_sterilization_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(SterileBatchCreate(**{'name': 'Sterilization Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Sterilization.'}))
    assert created.id is not None
    updated = svc.update(created.id, SterileBatchUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_sterilization_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(SterileBatchCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        SterileBatchBulkCreate(items=[SterileBatchCreate(**{'name': 'Sterilization Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Sterilization.'}), SterileBatchCreate(**{'name': 'Sterilization Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Sterilization.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
