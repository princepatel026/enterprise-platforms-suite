"""Application service tests for Investigations."""
from __future__ import annotations

import pytest

from app.application.schemas.cases import (
    InvestigationCaseBulkCreate,
    InvestigationCaseCreate,
    InvestigationCaseUpdate,
)
from app.application.services.cases import InvestigationCaseService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.cases import SQLiteInvestigationCaseRepository


def _make_service(tmp_path) -> tuple[InvestigationCaseService, EventBus]:
    repo = SQLiteInvestigationCaseRepository(DatabaseManager(tmp_path / "cases_svc.db"))
    bus = EventBus()
    return InvestigationCaseService(repo=repo, event_bus=bus), bus


def test_cases_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(InvestigationCaseCreate(**{'name': 'Investigations Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Investigations.'}))
    assert created.id is not None
    updated = svc.update(created.id, InvestigationCaseUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_cases_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(InvestigationCaseCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        InvestigationCaseBulkCreate(items=[InvestigationCaseCreate(**{'name': 'Investigations Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Investigations.'}), InvestigationCaseCreate(**{'name': 'Investigations Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Investigations.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
