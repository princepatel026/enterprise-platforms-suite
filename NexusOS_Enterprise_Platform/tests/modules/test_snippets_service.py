"""Application service tests for Code Snippet Vault."""
from __future__ import annotations

import pytest

from app.application.schemas.snippets import (
    CodeSnippetBulkCreate,
    CodeSnippetCreate,
    CodeSnippetUpdate,
)
from app.application.services.snippets import CodeSnippetService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.snippets import SQLiteCodeSnippetRepository


def _make_service(tmp_path) -> tuple[CodeSnippetService, EventBus]:
    repo = SQLiteCodeSnippetRepository(DatabaseManager(tmp_path / "snippets_svc.db"))
    bus = EventBus()
    return CodeSnippetService(repo=repo, event_bus=bus), bus


def test_snippets_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(CodeSnippetCreate(**{'name': 'SQLite WAL Connection', 'category': 'python', 'status': 'favorite', 'use_count': 31, 'stars': 5, 'line_count': 12, 'priority': 1, 'notes': 'PRAGMA journal_mode=WAL;'}))
    assert created.id is not None
    updated = svc.update(created.id, CodeSnippetUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.use_count == created.use_count + 5
    svc.transition_status(created.id, 'deprecated')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_snippets_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(CodeSnippetCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        CodeSnippetBulkCreate(items=[CodeSnippetCreate(**{'name': 'SQLite WAL Connection', 'category': 'python', 'status': 'favorite', 'use_count': 31, 'stars': 5, 'line_count': 12, 'priority': 1, 'notes': 'PRAGMA journal_mode=WAL;'}), CodeSnippetCreate(**{'name': 'Pytest Fixture Factory', 'category': 'testing', 'status': 'verified', 'use_count': 18, 'stars': 4, 'line_count': 18, 'priority': 2, 'notes': 'Reusable tmp_path DB'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
