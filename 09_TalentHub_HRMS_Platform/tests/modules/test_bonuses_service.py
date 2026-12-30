"""Application service tests for Bonuses."""
from __future__ import annotations

import pytest

from app.application.schemas.bonuses import (
    BonusAwardBulkCreate,
    BonusAwardCreate,
    BonusAwardUpdate,
)
from app.application.services.bonuses import BonusAwardService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.bonuses import SQLiteBonusAwardRepository


def _make_service(tmp_path) -> tuple[BonusAwardService, EventBus]:
    repo = SQLiteBonusAwardRepository(DatabaseManager(tmp_path / "bonuses_svc.db"))
    bus = EventBus()
    return BonusAwardService(repo=repo, event_bus=bus), bus


def test_bonuses_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(BonusAwardCreate(**{'name': 'Bonuses Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Bonuses.'}))
    assert created.id is not None
    updated = svc.update(created.id, BonusAwardUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_bonuses_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(BonusAwardCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        BonusAwardBulkCreate(items=[BonusAwardCreate(**{'name': 'Bonuses Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Bonuses.'}), BonusAwardCreate(**{'name': 'Bonuses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Bonuses.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
