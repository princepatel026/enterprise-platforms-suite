"""Application service tests for Capstone Projects."""
from __future__ import annotations

import pytest

from app.application.schemas.projects import (
    CapstoneProjectBulkCreate,
    CapstoneProjectCreate,
    CapstoneProjectUpdate,
)
from app.application.services.projects import CapstoneProjectService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.projects import SQLiteCapstoneProjectRepository


def _make_service(tmp_path) -> tuple[CapstoneProjectService, EventBus]:
    repo = SQLiteCapstoneProjectRepository(DatabaseManager(tmp_path / "projects_svc.db"))
    bus = EventBus()
    return CapstoneProjectService(repo=repo, event_bus=bus), bus


def test_projects_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CapstoneProjectCreate(**{'name': 'Capstone Projects Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Capstone Projects.'}))
    assert created.id is not None
    updated = svc.update(created.id, CapstoneProjectUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_projects_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CapstoneProjectCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CapstoneProjectBulkCreate(items=[CapstoneProjectCreate(**{'name': 'Capstone Projects Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Capstone Projects.'}), CapstoneProjectCreate(**{'name': 'Capstone Projects Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Capstone Projects.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
