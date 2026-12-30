"""Application service tests for Threat Actors."""
from __future__ import annotations

import pytest

from app.application.schemas.threats import (
    ThreatCampaignBulkCreate,
    ThreatCampaignCreate,
    ThreatCampaignUpdate,
)
from app.application.services.threats import ThreatCampaignService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.threats import SQLiteThreatCampaignRepository


def _make_service(tmp_path) -> tuple[ThreatCampaignService, EventBus]:
    repo = SQLiteThreatCampaignRepository(DatabaseManager(tmp_path / "threats_svc.db"))
    bus = EventBus()
    return ThreatCampaignService(repo=repo, event_bus=bus), bus


def test_threats_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ThreatCampaignCreate(**{'name': 'Threat Actors Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Threat Actors.'}))
    assert created.id is not None
    updated = svc.update(created.id, ThreatCampaignUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_threats_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ThreatCampaignCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ThreatCampaignBulkCreate(items=[ThreatCampaignCreate(**{'name': 'Threat Actors Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Threat Actors.'}), ThreatCampaignCreate(**{'name': 'Threat Actors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Threat Actors.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
