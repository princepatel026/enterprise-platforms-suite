"""Application service tests for Rehab Therapy."""
from __future__ import annotations

import pytest

from app.application.schemas.rehab import (
    RehabSessionBulkCreate,
    RehabSessionCreate,
    RehabSessionUpdate,
)
from app.application.services.rehab import RehabSessionService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.rehab import SQLiteRehabSessionRepository


def _make_service(tmp_path) -> tuple[RehabSessionService, EventBus]:
    repo = SQLiteRehabSessionRepository(DatabaseManager(tmp_path / "rehab_svc.db"))
    bus = EventBus()
    return RehabSessionService(repo=repo, event_bus=bus), bus


def test_rehab_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(RehabSessionCreate(**{'name': 'Rehab Therapy Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Rehab Therapy.'}))
    assert created.id is not None
    updated = svc.update(created.id, RehabSessionUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_rehab_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(RehabSessionCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        RehabSessionBulkCreate(items=[RehabSessionCreate(**{'name': 'Rehab Therapy Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Rehab Therapy.'}), RehabSessionCreate(**{'name': 'Rehab Therapy Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Rehab Therapy.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
