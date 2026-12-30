"""Application service tests for Secrets Vault."""
from __future__ import annotations

import pytest

from app.application.schemas.secrets_meta import (
    SecretMetadataBulkCreate,
    SecretMetadataCreate,
    SecretMetadataUpdate,
)
from app.application.services.secrets_meta import SecretMetadataService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.secrets_meta import SQLiteSecretMetadataRepository


def _make_service(tmp_path) -> tuple[SecretMetadataService, EventBus]:
    repo = SQLiteSecretMetadataRepository(DatabaseManager(tmp_path / "secrets_meta_svc.db"))
    bus = EventBus()
    return SecretMetadataService(repo=repo, event_bus=bus), bus


def test_secrets_meta_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(SecretMetadataCreate(**{'name': 'Secrets Vault Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Secrets Vault.'}))
    assert created.id is not None
    updated = svc.update(created.id, SecretMetadataUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_secrets_meta_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(SecretMetadataCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        SecretMetadataBulkCreate(items=[SecretMetadataCreate(**{'name': 'Secrets Vault Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Secrets Vault.'}), SecretMetadataCreate(**{'name': 'Secrets Vault Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Secrets Vault.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
