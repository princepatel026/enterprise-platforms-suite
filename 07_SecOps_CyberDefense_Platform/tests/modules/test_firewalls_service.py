"""Application service tests for Firewall Rules."""
from __future__ import annotations

import pytest

from app.application.schemas.firewalls import (
    FirewallRuleBulkCreate,
    FirewallRuleCreate,
    FirewallRuleUpdate,
)
from app.application.services.firewalls import FirewallRuleService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.firewalls import SQLiteFirewallRuleRepository


def _make_service(tmp_path) -> tuple[FirewallRuleService, EventBus]:
    repo = SQLiteFirewallRuleRepository(DatabaseManager(tmp_path / "firewalls_svc.db"))
    bus = EventBus()
    return FirewallRuleService(repo=repo, event_bus=bus), bus


def test_firewalls_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(FirewallRuleCreate(**{'name': 'Firewall Rules Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Firewall Rules.'}))
    assert created.id is not None
    updated = svc.update(created.id, FirewallRuleUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_firewalls_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(FirewallRuleCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        FirewallRuleBulkCreate(items=[FirewallRuleCreate(**{'name': 'Firewall Rules Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Firewall Rules.'}), FirewallRuleCreate(**{'name': 'Firewall Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Firewall Rules.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
