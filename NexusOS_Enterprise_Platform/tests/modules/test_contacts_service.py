"""Application service tests for CRM Contacts."""
from __future__ import annotations

import pytest

from app.application.schemas.contacts import (
    ContactBulkCreate,
    ContactCreate,
    ContactUpdate,
)
from app.application.services.contacts import ContactService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.contacts import SQLiteContactRepository


def _make_service(tmp_path) -> tuple[ContactService, EventBus]:
    repo = SQLiteContactRepository(DatabaseManager(tmp_path / "contacts_svc.db"))
    bus = EventBus()
    return ContactService(repo=repo, event_bus=bus), bus


def test_contacts_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(ContactCreate(**{'name': 'Aarav Sharma', 'category': 'partner', 'status': 'vip', 'interactions': 12, 'score': 92, 'follow_up_days': 7, 'priority': 1, 'notes': 'aarav@example.com'}))
    assert created.id is not None
    updated = svc.update(created.id, ContactUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.interactions == created.interactions + 5
    svc.transition_status(created.id, 'inactive')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_contacts_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(ContactCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        ContactBulkCreate(items=[ContactCreate(**{'name': 'Aarav Sharma', 'category': 'partner', 'status': 'vip', 'interactions': 12, 'score': 92, 'follow_up_days': 7, 'priority': 1, 'notes': 'aarav@example.com'}), ContactCreate(**{'name': 'Maya Patel', 'category': 'client', 'status': 'lead', 'interactions': 3, 'score': 68, 'follow_up_days': 14, 'priority': 3, 'notes': 'maya@example.com'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
