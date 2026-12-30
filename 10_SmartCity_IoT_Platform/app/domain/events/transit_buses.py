"""Typed domain events emitted by the City Buses module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.transit_buses import TransitBus


EVENT_CREATED = "transit_buses.created"
EVENT_UPDATED = "transit_buses.updated"
EVENT_DELETED = "transit_buses.deleted"
EVENT_STATUS_CHANGED = "transit_buses.status_changed"
EVENT_METRIC_ADVANCED = "transit_buses.metric_advanced"
EVENT_BULK_CREATED = "transit_buses.bulk_created"


def build_created_event(item: TransitBus) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="transit_buses",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: TransitBus, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="transit_buses",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="transit_buses",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: TransitBus, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="transit_buses",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: TransitBus, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="transit_buses",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="transit_buses",
        entity_id=None,
        payload={"count": count},
    )
