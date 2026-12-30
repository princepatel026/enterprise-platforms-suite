"""Application service tests for Records Vault."""
from __future__ import annotations

import pytest

from app.application.schemas.mortuary import (
    MortuaryRecordBulkCreate,
    MortuaryRecordCreate,
    MortuaryRecordUpdate,
)
from app.application.services.mortuary import MortuaryRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.mortuary import SQLiteMortuaryRecordRepository


def _make_service(tmp_path) -> tuple[MortuaryRecordService, EventBus]:
    repo = SQLiteMortuaryRecordRepository(DatabaseManager(tmp_path / "mortuary_svc.db"))
    bus = EventBus()
    return MortuaryRecordService(repo=repo, event_bus=bus), bus


def test_mortuary_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(MortuaryRecordCreate(**{'name': 'Records Vault Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Records Vault.'}))
    assert created.id is not None
    updated = svc.update(created.id, MortuaryRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_mortuary_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(MortuaryRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        MortuaryRecordBulkCreate(items=[MortuaryRecordCreate(**{'name': 'Records Vault Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Records Vault.'}), MortuaryRecordCreate(**{'name': 'Records Vault Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Records Vault.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
