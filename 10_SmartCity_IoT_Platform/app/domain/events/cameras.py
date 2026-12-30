"""Typed domain events emitted by the Traffic Cameras module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.cameras import TrafficCam


EVENT_CREATED = "cameras.created"
EVENT_UPDATED = "cameras.updated"
EVENT_DELETED = "cameras.deleted"
EVENT_STATUS_CHANGED = "cameras.status_changed"
EVENT_METRIC_ADVANCED = "cameras.metric_advanced"
EVENT_BULK_CREATED = "cameras.bulk_created"


def build_created_event(item: TrafficCam) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="cameras",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: TrafficCam, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="cameras",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="cameras",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: TrafficCam, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="cameras",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: TrafficCam, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="cameras",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="cameras",
        entity_id=None,
        payload={"count": count},
    )
