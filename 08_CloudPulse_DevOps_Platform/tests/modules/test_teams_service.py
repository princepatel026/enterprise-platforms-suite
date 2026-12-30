"""Application service tests for Service Teams."""
from __future__ import annotations

import pytest

from app.application.schemas.teams import (
    ServiceOwnerBulkCreate,
    ServiceOwnerCreate,
    ServiceOwnerUpdate,
)
from app.application.services.teams import ServiceOwnerService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.teams import SQLiteServiceOwnerRepository


def _make_service(tmp_path) -> tuple[ServiceOwnerService, EventBus]:
    repo = SQLiteServiceOwnerRepository(DatabaseManager(tmp_path / "teams_svc.db"))
    bus = EventBus()
    return ServiceOwnerService(repo=repo, event_bus=bus), bus


def test_teams_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ServiceOwnerCreate(**{'name': 'Service Teams Record Alpha', 'category': 'org', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Service Teams.'}))
    assert created.id is not None
    updated = svc.update(created.id, ServiceOwnerUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_teams_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ServiceOwnerCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ServiceOwnerBulkCreate(items=[ServiceOwnerCreate(**{'name': 'Service Teams Record Alpha', 'category': 'org', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Service Teams.'}), ServiceOwnerCreate(**{'name': 'Service Teams Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Service Teams.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
