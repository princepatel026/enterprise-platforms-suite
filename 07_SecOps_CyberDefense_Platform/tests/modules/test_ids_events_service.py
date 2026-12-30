"""Application service tests for IDS Signatures."""
from __future__ import annotations

import pytest

from app.application.schemas.ids_events import (
    IdsSignatureBulkCreate,
    IdsSignatureCreate,
    IdsSignatureUpdate,
)
from app.application.services.ids_events import IdsSignatureService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.ids_events import SQLiteIdsSignatureRepository


def _make_service(tmp_path) -> tuple[IdsSignatureService, EventBus]:
    repo = SQLiteIdsSignatureRepository(DatabaseManager(tmp_path / "ids_events_svc.db"))
    bus = EventBus()
    return IdsSignatureService(repo=repo, event_bus=bus), bus


def test_ids_events_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(IdsSignatureCreate(**{'name': 'IDS Signatures Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for IDS Signatures.'}))
    assert created.id is not None
    updated = svc.update(created.id, IdsSignatureUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_ids_events_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(IdsSignatureCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        IdsSignatureBulkCreate(items=[IdsSignatureCreate(**{'name': 'IDS Signatures Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for IDS Signatures.'}), IdsSignatureCreate(**{'name': 'IDS Signatures Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for IDS Signatures.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
