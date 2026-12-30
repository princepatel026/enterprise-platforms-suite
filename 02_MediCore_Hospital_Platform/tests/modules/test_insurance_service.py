"""Application service tests for Insurance Claims."""
from __future__ import annotations

import pytest

from app.application.schemas.insurance import (
    InsuranceClaimBulkCreate,
    InsuranceClaimCreate,
    InsuranceClaimUpdate,
)
from app.application.services.insurance import InsuranceClaimService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.insurance import SQLiteInsuranceClaimRepository


def _make_service(tmp_path) -> tuple[InsuranceClaimService, EventBus]:
    repo = SQLiteInsuranceClaimRepository(DatabaseManager(tmp_path / "insurance_svc.db"))
    bus = EventBus()
    return InsuranceClaimService(repo=repo, event_bus=bus), bus


def test_insurance_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(InsuranceClaimCreate(**{'name': 'Insurance Claims Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Insurance Claims.'}))
    assert created.id is not None
    updated = svc.update(created.id, InsuranceClaimUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_insurance_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(InsuranceClaimCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        InsuranceClaimBulkCreate(items=[InsuranceClaimCreate(**{'name': 'Insurance Claims Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Insurance Claims.'}), InsuranceClaimCreate(**{'name': 'Insurance Claims Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Insurance Claims.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
