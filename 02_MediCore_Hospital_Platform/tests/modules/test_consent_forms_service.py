"""Application service tests for Consent Forms."""
from __future__ import annotations

import pytest

from app.application.schemas.consent_forms import (
    ConsentFormBulkCreate,
    ConsentFormCreate,
    ConsentFormUpdate,
)
from app.application.services.consent_forms import ConsentFormService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.consent_forms import SQLiteConsentFormRepository


def _make_service(tmp_path) -> tuple[ConsentFormService, EventBus]:
    repo = SQLiteConsentFormRepository(DatabaseManager(tmp_path / "consent_forms_svc.db"))
    bus = EventBus()
    return ConsentFormService(repo=repo, event_bus=bus), bus


def test_consent_forms_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ConsentFormCreate(**{'name': 'Consent Forms Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Consent Forms.'}))
    assert created.id is not None
    updated = svc.update(created.id, ConsentFormUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_consent_forms_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ConsentFormCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ConsentFormBulkCreate(items=[ConsentFormCreate(**{'name': 'Consent Forms Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Consent Forms.'}), ConsentFormCreate(**{'name': 'Consent Forms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Consent Forms.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
