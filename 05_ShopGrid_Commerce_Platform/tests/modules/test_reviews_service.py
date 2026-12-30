"""Application service tests for Reviews."""
from __future__ import annotations

import pytest

from app.application.schemas.reviews import (
    ProductReviewBulkCreate,
    ProductReviewCreate,
    ProductReviewUpdate,
)
from app.application.services.reviews import ProductReviewService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.reviews import SQLiteProductReviewRepository


def _make_service(tmp_path) -> tuple[ProductReviewService, EventBus]:
    repo = SQLiteProductReviewRepository(DatabaseManager(tmp_path / "reviews_svc.db"))
    bus = EventBus()
    return ProductReviewService(repo=repo, event_bus=bus), bus


def test_reviews_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ProductReviewCreate(**{'name': 'Reviews Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Reviews.'}))
    assert created.id is not None
    updated = svc.update(created.id, ProductReviewUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.metric_value == created.metric_value + 5
    svc.transition_status(created.id, 'completed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_reviews_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ProductReviewCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ProductReviewBulkCreate(items=[ProductReviewCreate(**{'name': 'Reviews Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Reviews.'}), ProductReviewCreate(**{'name': 'Reviews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Reviews.'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
