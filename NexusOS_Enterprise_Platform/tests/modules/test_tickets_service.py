"""Application service tests for Support Helpdesk."""
from __future__ import annotations

import pytest

from app.application.schemas.tickets import (
    SupportTicketBulkCreate,
    SupportTicketCreate,
    SupportTicketUpdate,
)
from app.application.services.tickets import SupportTicketService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.tickets import SQLiteSupportTicketRepository


def _make_service(tmp_path) -> tuple[SupportTicketService, EventBus]:
    repo = SQLiteSupportTicketRepository(DatabaseManager(tmp_path / "tickets_svc.db"))
    bus = EventBus()
    return SupportTicketService(repo=repo, event_bus=bus), bus


def test_tickets_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(SupportTicketCreate(**{'name': 'Export timeout on large DB', 'category': 'bug', 'status': 'triaged', 'response_minutes': 22, 'comments_count': 4, 'sla_minutes': 60, 'priority': 1, 'notes': 'Streaming fix queued'}))
    assert created.id is not None
    updated = svc.update(created.id, SupportTicketUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.response_minutes == created.response_minutes + 5
    svc.transition_status(created.id, 'closed')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_tickets_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(SupportTicketCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        SupportTicketBulkCreate(items=[SupportTicketCreate(**{'name': 'Export timeout on large DB', 'category': 'bug', 'status': 'triaged', 'response_minutes': 22, 'comments_count': 4, 'sla_minutes': 60, 'priority': 1, 'notes': 'Streaming fix queued'}), SupportTicketCreate(**{'name': 'Add dark mode contrast option', 'category': 'feature', 'status': 'open', 'response_minutes': 45, 'comments_count': 1, 'sla_minutes': 240, 'priority': 4, 'notes': 'UX backlog'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
