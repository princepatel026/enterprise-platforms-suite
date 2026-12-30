"""Application service tests for SEO Pages."""
from __future__ import annotations

import pytest

from app.application.schemas.seo_meta import (
    SeoMetadataBulkCreate,
    SeoMetadataCreate,
    SeoMetadataUpdate,
)
from app.application.services.seo_meta import SeoMetadataService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.seo_meta import SQLiteSeoMetadataRepository


def _make_service(tmp_path) -> tuple[SeoMetadataService, EventBus]:
    repo = SQLiteSeoMetadataRepository(DatabaseManager(tmp_path / "seo_meta_svc.db"))
    bus = EventBus()
    return SeoMetadataService(repo=repo, event_bus=bus), bus


def test_seo_meta_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(SeoMetadataCreate(**{'name': 'SEO Pages Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for SEO Pages.'}))
    assert created.id is not None
    updated = svc.update(created.id, SeoMetadataUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_seo_meta_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(SeoMetadataCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        SeoMetadataBulkCreate(items=[SeoMetadataCreate(**{'name': 'SEO Pages Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for SEO Pages.'}), SeoMetadataCreate(**{'name': 'SEO Pages Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for SEO Pages.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
