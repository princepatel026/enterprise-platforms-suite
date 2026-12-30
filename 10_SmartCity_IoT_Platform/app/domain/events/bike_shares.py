"""Typed domain events emitted by the Bike Sharing module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.bike_shares import BikeDock


EVENT_CREATED = "bike_shares.created"
EVENT_UPDATED = "bike_shares.updated"
EVENT_DELETED = "bike_shares.deleted"
EVENT_STATUS_CHANGED = "bike_shares.status_changed"
EVENT_METRIC_ADVANCED = "bike_shares.metric_advanced"
EVENT_BULK_CREATED = "bike_shares.bulk_created"


def build_created_event(item: BikeDock) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="bike_shares",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: BikeDock, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="bike_shares",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="bike_shares",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: BikeDock, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="bike_shares",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: BikeDock, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="bike_shares",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="bike_shares",
        entity_id=None,
        payload={"count": count},
    )
