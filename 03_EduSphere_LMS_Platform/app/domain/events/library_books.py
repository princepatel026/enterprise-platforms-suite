"""Typed domain events emitted by the Library Books module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.library_books import LibraryBook


EVENT_CREATED = "library_books.created"
EVENT_UPDATED = "library_books.updated"
EVENT_DELETED = "library_books.deleted"
EVENT_STATUS_CHANGED = "library_books.status_changed"
EVENT_METRIC_ADVANCED = "library_books.metric_advanced"
EVENT_BULK_CREATED = "library_books.bulk_created"


def build_created_event(item: LibraryBook) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="library_books",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: LibraryBook, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="library_books",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="library_books",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: LibraryBook, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="library_books",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: LibraryBook, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="library_books",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="library_books",
        entity_id=None,
        payload={"count": count},
    )
