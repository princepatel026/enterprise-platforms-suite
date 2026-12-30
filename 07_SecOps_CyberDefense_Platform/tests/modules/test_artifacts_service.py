"""Application service tests for Artifacts."""
from __future__ import annotations

import pytest

from app.application.schemas.artifacts import (
    ForensicArtifactBulkCreate,
    ForensicArtifactCreate,
    ForensicArtifactUpdate,
)
from app.application.services.artifacts import ForensicArtifactService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.artifacts import SQLiteForensicArtifactRepository


def _make_service(tmp_path) -> tuple[ForensicArtifactService, EventBus]:
    repo = SQLiteForensicArtifactRepository(DatabaseManager(tmp_path / "artifacts_svc.db"))
    bus = EventBus()
    return ForensicArtifactService(repo=repo, event_bus=bus), bus


def test_artifacts_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ForensicArtifactCreate(**{'name': 'Artifacts Record Alpha', 'category': 'forensics', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Artifacts.'}))
    assert created.id is not None
    updated = svc.update(created.id, ForensicArtifactUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_artifacts_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ForensicArtifactCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ForensicArtifactBulkCreate(items=[ForensicArtifactCreate(**{'name': 'Artifacts Record Alpha', 'category': 'forensics', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Artifacts.'}), ForensicArtifactCreate(**{'name': 'Artifacts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Artifacts.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
