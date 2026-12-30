"""Typed domain events emitted by the GPS Pings module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.gps_pings import GpsCheckpoint


EVENT_CREATED = "gps_pings.created"
EVENT_UPDATED = "gps_pings.updated"
EVENT_DELETED = "gps_pings.deleted"
EVENT_STATUS_CHANGED = "gps_pings.status_changed"
EVENT_METRIC_ADVANCED = "gps_pings.metric_advanced"
EVENT_BULK_CREATED = "gps_pings.bulk_created"


def build_created_event(item: GpsCheckpoint) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="gps_pings",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: GpsCheckpoint, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="gps_pings",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="gps_pings",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: GpsCheckpoint, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="gps_pings",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: GpsCheckpoint, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="gps_pings",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="gps_pings",
        entity_id=None,
        payload={"count": count},
    )
