"""Application service tests for Budget Planner."""
from __future__ import annotations

import pytest

from app.application.schemas.budgets import (
    BudgetPlanBulkCreate,
    BudgetPlanCreate,
    BudgetPlanUpdate,
)
from app.application.services.budgets import BudgetPlanService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.budgets import SQLiteBudgetPlanRepository


def _make_service(tmp_path) -> tuple[BudgetPlanService, EventBus]:
    repo = SQLiteBudgetPlanRepository(DatabaseManager(tmp_path / "budgets_svc.db"))
    bus = EventBus()
    return BudgetPlanService(repo=repo, event_bus=bus), bus


def test_budgets_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(BudgetPlanCreate(**{'name': 'Groceries Monthly Budget', 'category': 'household', 'status': 'active', 'spent_cents': 28000, 'rollover_cents': 3000, 'limit_cents': 50000, 'priority': 2, 'notes': 'Monthly food cap'}))
    assert created.id is not None
    updated = svc.update(created.id, BudgetPlanUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.spent_cents == created.spent_cents + 5
    svc.transition_status(created.id, 'closed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_budgets_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(BudgetPlanCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        BudgetPlanBulkCreate(items=[BudgetPlanCreate(**{'name': 'Groceries Monthly Budget', 'category': 'household', 'status': 'active', 'spent_cents': 28000, 'rollover_cents': 3000, 'limit_cents': 50000, 'priority': 2, 'notes': 'Monthly food cap'}), BudgetPlanCreate(**{'name': 'Software Tools Budget', 'category': 'engineering', 'status': 'warning', 'spent_cents': 19000, 'rollover_cents': 0, 'limit_cents': 20000, 'priority': 1, 'notes': 'SaaS renewals'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
