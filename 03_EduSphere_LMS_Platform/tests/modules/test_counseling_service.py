"""Application service tests for Counseling."""
from __future__ import annotations

import pytest

from app.application.schemas.counseling import (
    CounselingNoteBulkCreate,
    CounselingNoteCreate,
    CounselingNoteUpdate,
)
from app.application.services.counseling import CounselingNoteService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.counseling import SQLiteCounselingNoteRepository


def _make_service(tmp_path) -> tuple[CounselingNoteService, EventBus]:
    repo = SQLiteCounselingNoteRepository(DatabaseManager(tmp_path / "counseling_svc.db"))
    bus = EventBus()
    return CounselingNoteService(repo=repo, event_bus=bus), bus


def test_counseling_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CounselingNoteCreate(**{'name': 'Counseling Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Counseling.'}))
    assert created.id is not None
    updated = svc.update(created.id, CounselingNoteUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_counseling_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CounselingNoteCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CounselingNoteBulkCreate(items=[CounselingNoteCreate(**{'name': 'Counseling Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Counseling.'}), CounselingNoteCreate(**{'name': 'Counseling Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Counseling.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
