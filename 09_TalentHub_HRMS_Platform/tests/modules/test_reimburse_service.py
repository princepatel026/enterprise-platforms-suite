"""Application service tests for Reimbursements."""
from __future__ import annotations

import pytest

from app.application.schemas.reimburse import (
    ExpenseClaimBulkCreate,
    ExpenseClaimCreate,
    ExpenseClaimUpdate,
)
from app.application.services.reimburse import ExpenseClaimService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.reimburse import SQLiteExpenseClaimRepository


def _make_service(tmp_path) -> tuple[ExpenseClaimService, EventBus]:
    repo = SQLiteExpenseClaimRepository(DatabaseManager(tmp_path / "reimburse_svc.db"))
    bus = EventBus()
    return ExpenseClaimService(repo=repo, event_bus=bus), bus


def test_reimburse_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ExpenseClaimCreate(**{'name': 'Reimbursements Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Reimbursements.'}))
    assert created.id is not None
    updated = svc.update(created.id, ExpenseClaimUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_reimburse_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ExpenseClaimCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ExpenseClaimBulkCreate(items=[ExpenseClaimCreate(**{'name': 'Reimbursements Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Reimbursements.'}), ExpenseClaimCreate(**{'name': 'Reimbursements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Reimbursements.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
