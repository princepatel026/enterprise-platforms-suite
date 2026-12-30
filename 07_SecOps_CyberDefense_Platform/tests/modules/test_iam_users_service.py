"""Application service tests for IAM Identities."""
from __future__ import annotations

import pytest

from app.application.schemas.iam_users import (
    IdentityRecordBulkCreate,
    IdentityRecordCreate,
    IdentityRecordUpdate,
)
from app.application.services.iam_users import IdentityRecordService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.iam_users import SQLiteIdentityRecordRepository


def _make_service(tmp_path) -> tuple[IdentityRecordService, EventBus]:
    repo = SQLiteIdentityRecordRepository(DatabaseManager(tmp_path / "iam_users_svc.db"))
    bus = EventBus()
    return IdentityRecordService(repo=repo, event_bus=bus), bus


def test_iam_users_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(IdentityRecordCreate(**{'name': 'IAM Identities Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for IAM Identities.'}))
    assert created.id is not None
    updated = svc.update(created.id, IdentityRecordUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_iam_users_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(IdentityRecordCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        IdentityRecordBulkCreate(items=[IdentityRecordCreate(**{'name': 'IAM Identities Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for IAM Identities.'}), IdentityRecordCreate(**{'name': 'IAM Identities Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for IAM Identities.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
