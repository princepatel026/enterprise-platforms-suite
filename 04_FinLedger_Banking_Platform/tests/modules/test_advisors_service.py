"""Application service tests for Advisors."""
from __future__ import annotations

import pytest

from app.application.schemas.advisors import (
    AdvisorProfileBulkCreate,
    AdvisorProfileCreate,
    AdvisorProfileUpdate,
)
from app.application.services.advisors import AdvisorProfileService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.advisors import SQLiteAdvisorProfileRepository


def _make_service(tmp_path) -> tuple[AdvisorProfileService, EventBus]:
    repo = SQLiteAdvisorProfileRepository(DatabaseManager(tmp_path / "advisors_svc.db"))
    bus = EventBus()
    return AdvisorProfileService(repo=repo, event_bus=bus), bus


def test_advisors_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(AdvisorProfileCreate(**{'name': 'Advisors Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Advisors.'}))
    assert created.id is not None
    updated = svc.update(created.id, AdvisorProfileUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_advisors_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(AdvisorProfileCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        AdvisorProfileBulkCreate(items=[AdvisorProfileCreate(**{'name': 'Advisors Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Advisors.'}), AdvisorProfileCreate(**{'name': 'Advisors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Advisors.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
