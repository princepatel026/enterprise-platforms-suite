"""Typed domain events emitted by the Addresses module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.addresses import AddressBook


EVENT_CREATED = "addresses.created"
EVENT_UPDATED = "addresses.updated"
EVENT_DELETED = "addresses.deleted"
EVENT_STATUS_CHANGED = "addresses.status_changed"
EVENT_METRIC_ADVANCED = "addresses.metric_advanced"
EVENT_BULK_CREATED = "addresses.bulk_created"


def build_created_event(item: AddressBook) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="addresses",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: AddressBook, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="addresses",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="addresses",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: AddressBook, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="addresses",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: AddressBook, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="addresses",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="addresses",
        entity_id=None,
        payload={"count": count},
    )
