"""Application service tests for Archives."""
from __future__ import annotations

import pytest

from app.application.schemas.archives import (
    AcademicArchiveBulkCreate,
    AcademicArchiveCreate,
    AcademicArchiveUpdate,
)
from app.application.services.archives import AcademicArchiveService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.archives import SQLiteAcademicArchiveRepository


def _make_service(tmp_path) -> tuple[AcademicArchiveService, EventBus]:
    repo = SQLiteAcademicArchiveRepository(DatabaseManager(tmp_path / "archives_svc.db"))
    bus = EventBus()
    return AcademicArchiveService(repo=repo, event_bus=bus), bus


def test_archives_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(AcademicArchiveCreate(**{'name': 'Archives Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Archives.'}))
    assert created.id is not None
    updated = svc.update(created.id, AcademicArchiveUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_archives_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(AcademicArchiveCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        AcademicArchiveBulkCreate(items=[AcademicArchiveCreate(**{'name': 'Archives Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Archives.'}), AcademicArchiveCreate(**{'name': 'Archives Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Archives.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
