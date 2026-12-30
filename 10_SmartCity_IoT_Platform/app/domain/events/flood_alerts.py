"""Typed domain events emitted by the Flood Alerts module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.flood_alerts import FloodSensor


EVENT_CREATED = "flood_alerts.created"
EVENT_UPDATED = "flood_alerts.updated"
EVENT_DELETED = "flood_alerts.deleted"
EVENT_STATUS_CHANGED = "flood_alerts.status_changed"
EVENT_METRIC_ADVANCED = "flood_alerts.metric_advanced"
EVENT_BULK_CREATED = "flood_alerts.bulk_created"


def build_created_event(item: FloodSensor) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="flood_alerts",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: FloodSensor, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="flood_alerts",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="flood_alerts",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: FloodSensor, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="flood_alerts",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: FloodSensor, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="flood_alerts",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="flood_alerts",
        entity_id=None,
        payload={"count": count},
    )
