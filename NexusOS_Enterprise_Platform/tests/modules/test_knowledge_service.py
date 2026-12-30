"""Application service tests for Knowledge Base."""
from __future__ import annotations

import pytest

from app.application.schemas.knowledge import (
    ArticleBulkCreate,
    ArticleCreate,
    ArticleUpdate,
)
from app.application.services.knowledge import ArticleService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.knowledge import SQLiteArticleRepository


def _make_service(tmp_path) -> tuple[ArticleService, EventBus]:
    repo = SQLiteArticleRepository(DatabaseManager(tmp_path / "knowledge_svc.db"))
    bus = EventBus()
    return ArticleService(repo=repo, event_bus=bus), bus


def test_knowledge_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ArticleCreate(**{'name': 'Onboarding Runbook', 'category': 'ops', 'status': 'published', 'view_count': 154, 'helpful_votes': 28, 'target_views': 100, 'priority': 1, 'notes': 'Start-to-finish guide'}))
    assert created.id is not None
    updated = svc.update(created.id, ArticleUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.view_count == created.view_count + 5
    svc.transition_status(created.id, 'archived')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_knowledge_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ArticleCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ArticleBulkCreate(items=[ArticleCreate(**{'name': 'Onboarding Runbook', 'category': 'ops', 'status': 'published', 'view_count': 154, 'helpful_votes': 28, 'target_views': 100, 'priority': 1, 'notes': 'Start-to-finish guide'}), ArticleCreate(**{'name': 'Release Checklist', 'category': 'engineering', 'status': 'reviewed', 'view_count': 64, 'helpful_votes': 11, 'target_views': 80, 'priority': 2, 'notes': 'Verify CI green'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
