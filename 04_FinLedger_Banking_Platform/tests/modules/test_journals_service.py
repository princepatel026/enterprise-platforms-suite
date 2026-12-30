"""Application service tests for Journal Entries."""
from __future__ import annotations

import pytest

from app.application.schemas.journals import (
    JournalBatchBulkCreate,
    JournalBatchCreate,
    JournalBatchUpdate,
)
from app.application.services.journals import JournalBatchService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.journals import SQLiteJournalBatchRepository


def _make_service(tmp_path) -> tuple[JournalBatchService, EventBus]:
    repo = SQLiteJournalBatchRepository(DatabaseManager(tmp_path / "journals_svc.db"))
    bus = EventBus()
    return JournalBatchService(repo=repo, event_bus=bus), bus


def test_journals_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(JournalBatchCreate(**{'name': 'Journal Entries Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Journal Entries.'}))
    assert created.id is not None
    updated = svc.update(created.id, JournalBatchUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_journals_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(JournalBatchCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        JournalBatchBulkCreate(items=[JournalBatchCreate(**{'name': 'Journal Entries Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Journal Entries.'}), JournalBatchCreate(**{'name': 'Journal Entries Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Journal Entries.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
