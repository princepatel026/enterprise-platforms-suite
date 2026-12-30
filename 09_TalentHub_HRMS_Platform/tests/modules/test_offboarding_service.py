"""Application service tests for Offboarding."""
from __future__ import annotations

import pytest

from app.application.schemas.offboarding import (
    OffboardingTaskBulkCreate,
    OffboardingTaskCreate,
    OffboardingTaskUpdate,
)
from app.application.services.offboarding import OffboardingTaskService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.offboarding import SQLiteOffboardingTaskRepository


def _make_service(tmp_path) -> tuple[OffboardingTaskService, EventBus]:
    repo = SQLiteOffboardingTaskRepository(DatabaseManager(tmp_path / "offboarding_svc.db"))
    bus = EventBus()
    return OffboardingTaskService(repo=repo, event_bus=bus), bus


def test_offboarding_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(OffboardingTaskCreate(**{'name': 'Offboarding Record Alpha', 'category': 'lifecycle', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Offboarding.'}))
    assert created.id is not None
    updated = svc.update(created.id, OffboardingTaskUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_offboarding_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(OffboardingTaskCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        OffboardingTaskBulkCreate(items=[OffboardingTaskCreate(**{'name': 'Offboarding Record Alpha', 'category': 'lifecycle', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Offboarding.'}), OffboardingTaskCreate(**{'name': 'Offboarding Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Offboarding.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
