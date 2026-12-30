"""Application service tests for Loans."""
from __future__ import annotations

import pytest

from app.application.schemas.loans import (
    LoanAccountBulkCreate,
    LoanAccountCreate,
    LoanAccountUpdate,
)
from app.application.services.loans import LoanAccountService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.loans import SQLiteLoanAccountRepository


def _make_service(tmp_path) -> tuple[LoanAccountService, EventBus]:
    repo = SQLiteLoanAccountRepository(DatabaseManager(tmp_path / "loans_svc.db"))
    bus = EventBus()
    return LoanAccountService(repo=repo, event_bus=bus), bus


def test_loans_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(LoanAccountCreate(**{'name': 'Loans Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Loans.'}))
    assert created.id is not None
    updated = svc.update(created.id, LoanAccountUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_loans_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(LoanAccountCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        LoanAccountBulkCreate(items=[LoanAccountCreate(**{'name': 'Loans Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Loans.'}), LoanAccountCreate(**{'name': 'Loans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Loans.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
