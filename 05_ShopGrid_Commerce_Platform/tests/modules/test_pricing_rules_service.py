"""Application service tests for Pricing Rules."""
from __future__ import annotations

import pytest

from app.application.schemas.pricing_rules import (
    PricingRuleBulkCreate,
    PricingRuleCreate,
    PricingRuleUpdate,
)
from app.application.services.pricing_rules import PricingRuleService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.pricing_rules import SQLitePricingRuleRepository


def _make_service(tmp_path) -> tuple[PricingRuleService, EventBus]:
    repo = SQLitePricingRuleRepository(DatabaseManager(tmp_path / "pricing_rules_svc.db"))
    bus = EventBus()
    return PricingRuleService(repo=repo, event_bus=bus), bus


def test_pricing_rules_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(PricingRuleCreate(**{'name': 'Pricing Rules Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Pricing Rules.'}))
    assert created.id is not None
    updated = svc.update(created.id, PricingRuleUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_pricing_rules_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(PricingRuleCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        PricingRuleBulkCreate(items=[PricingRuleCreate(**{'name': 'Pricing Rules Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Pricing Rules.'}), PricingRuleCreate(**{'name': 'Pricing Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Pricing Rules.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
