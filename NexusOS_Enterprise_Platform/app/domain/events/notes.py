"""Typed domain events emitted by the Knowledge Notes module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.notes import Note


EVENT_CREATED = "notes.created"
EVENT_UPDATED = "notes.updated"
EVENT_DELETED = "notes.deleted"
EVENT_STATUS_CHANGED = "notes.status_changed"
EVENT_METRIC_ADVANCED = "notes.metric_advanced"
EVENT_BULK_CREATED = "notes.bulk_created"


def build_created_event(item: Note) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="notes",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: Note, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="notes",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="notes",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: Note, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="notes",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: Note, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="notes",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.word_count, "target": item.target_words},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="notes",
        entity_id=None,
        payload={"count": count},
    )
