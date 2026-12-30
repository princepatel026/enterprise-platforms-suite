"""Application service tests for Expense Tracker."""
from __future__ import annotations

import pytest

from app.application.schemas.expenses import (
    ExpenseBulkCreate,
    ExpenseCreate,
    ExpenseUpdate,
)
from app.application.services.expenses import ExpenseService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.expenses import SQLiteExpenseRepository


def _make_service(tmp_path) -> tuple[ExpenseService, EventBus]:
    repo = SQLiteExpenseRepository(DatabaseManager(tmp_path / "expenses_svc.db"))
    bus = EventBus()
    return ExpenseService(repo=repo, event_bus=bus), bus


def test_expenses_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ExpenseCreate(**{'name': 'Cloud Hosting Invoice', 'category': 'infrastructure', 'status': 'approved', 'amount_cents': 4900, 'tax_percent': 18, 'budget_cents': 20000, 'priority': 2, 'notes': 'Monthly compute'}))
    assert created.id is not None
    updated = svc.update(created.id, ExpenseUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.amount_cents == created.amount_cents + 5
    svc.transition_status(created.id, 'rejected')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_expenses_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ExpenseCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ExpenseBulkCreate(items=[ExpenseCreate(**{'name': 'Cloud Hosting Invoice', 'category': 'infrastructure', 'status': 'approved', 'amount_cents': 4900, 'tax_percent': 18, 'budget_cents': 20000, 'priority': 2, 'notes': 'Monthly compute'}), ExpenseCreate(**{'name': 'Office Supplies', 'category': 'operations', 'status': 'pending', 'amount_cents': 2350, 'tax_percent': 10, 'budget_cents': 10000, 'priority': 4, 'notes': 'Notebooks and pens'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
