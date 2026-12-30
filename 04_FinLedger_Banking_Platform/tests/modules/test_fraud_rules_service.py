"""Application service tests for Fraud Rules."""
from __future__ import annotations

import pytest

from app.application.schemas.fraud_rules import (
    FraudRuleBulkCreate,
    FraudRuleCreate,
    FraudRuleUpdate,
)
from app.application.services.fraud_rules import FraudRuleService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.fraud_rules import SQLiteFraudRuleRepository


def _make_service(tmp_path) -> tuple[FraudRuleService, EventBus]:
    repo = SQLiteFraudRuleRepository(DatabaseManager(tmp_path / "fraud_rules_svc.db"))
    bus = EventBus()
    return FraudRuleService(repo=repo, event_bus=bus), bus


def test_fraud_rules_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(FraudRuleCreate(**{'name': 'Fraud Rules Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Fraud Rules.'}))
    assert created.id is not None
    updated = svc.update(created.id, FraudRuleUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_fraud_rules_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(FraudRuleCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        FraudRuleBulkCreate(items=[FraudRuleCreate(**{'name': 'Fraud Rules Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Fraud Rules.'}), FraudRuleCreate(**{'name': 'Fraud Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Fraud Rules.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
