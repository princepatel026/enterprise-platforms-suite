"""Application service tests for Chargebacks."""
from __future__ import annotations

import pytest

from app.application.schemas.chargebacks import (
    ChargebackCaseBulkCreate,
    ChargebackCaseCreate,
    ChargebackCaseUpdate,
)
from app.application.services.chargebacks import ChargebackCaseService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.chargebacks import SQLiteChargebackCaseRepository


def _make_service(tmp_path) -> tuple[ChargebackCaseService, EventBus]:
    repo = SQLiteChargebackCaseRepository(DatabaseManager(tmp_path / "chargebacks_svc.db"))
    bus = EventBus()
    return ChargebackCaseService(repo=repo, event_bus=bus), bus


def test_chargebacks_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ChargebackCaseCreate(**{'name': 'Chargebacks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Chargebacks.'}))
    assert created.id is not None
    updated = svc.update(created.id, ChargebackCaseUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_chargebacks_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ChargebackCaseCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ChargebackCaseBulkCreate(items=[ChargebackCaseCreate(**{'name': 'Chargebacks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Chargebacks.'}), ChargebackCaseCreate(**{'name': 'Chargebacks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Chargebacks.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
