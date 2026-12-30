"""Typed domain events emitted by the Operating Rooms module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.operating_rooms import OperatingRoom


EVENT_CREATED = "operating_rooms.created"
EVENT_UPDATED = "operating_rooms.updated"
EVENT_DELETED = "operating_rooms.deleted"
EVENT_STATUS_CHANGED = "operating_rooms.status_changed"
EVENT_METRIC_ADVANCED = "operating_rooms.metric_advanced"
EVENT_BULK_CREATED = "operating_rooms.bulk_created"


def build_created_event(item: OperatingRoom) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="operating_rooms",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: OperatingRoom, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="operating_rooms",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="operating_rooms",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: OperatingRoom, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="operating_rooms",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: OperatingRoom, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="operating_rooms",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="operating_rooms",
        entity_id=None,
        payload={"count": count},
    )
