"""Application service tests for Playbooks."""
from __future__ import annotations

import pytest

from app.application.schemas.playbooks import (
    ResponsePlaybookBulkCreate,
    ResponsePlaybookCreate,
    ResponsePlaybookUpdate,
)
from app.application.services.playbooks import ResponsePlaybookService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.playbooks import SQLiteResponsePlaybookRepository


def _make_service(tmp_path) -> tuple[ResponsePlaybookService, EventBus]:
    repo = SQLiteResponsePlaybookRepository(DatabaseManager(tmp_path / "playbooks_svc.db"))
    bus = EventBus()
    return ResponsePlaybookService(repo=repo, event_bus=bus), bus


def test_playbooks_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ResponsePlaybookCreate(**{'name': 'Playbooks Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Playbooks.'}))
    assert created.id is not None
    updated = svc.update(created.id, ResponsePlaybookUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_playbooks_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ResponsePlaybookCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ResponsePlaybookBulkCreate(items=[ResponsePlaybookCreate(**{'name': 'Playbooks Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Playbooks.'}), ResponsePlaybookCreate(**{'name': 'Playbooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Playbooks.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
