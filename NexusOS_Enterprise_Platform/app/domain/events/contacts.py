"""Typed domain events emitted by the CRM Contacts module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.contacts import Contact


EVENT_CREATED = "contacts.created"
EVENT_UPDATED = "contacts.updated"
EVENT_DELETED = "contacts.deleted"
EVENT_STATUS_CHANGED = "contacts.status_changed"
EVENT_METRIC_ADVANCED = "contacts.metric_advanced"
EVENT_BULK_CREATED = "contacts.bulk_created"


def build_created_event(item: Contact) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="contacts",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: Contact, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="contacts",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="contacts",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: Contact, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="contacts",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: Contact, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="contacts",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.interactions, "target": item.follow_up_days},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="contacts",
        entity_id=None,
        payload={"count": count},
    )
