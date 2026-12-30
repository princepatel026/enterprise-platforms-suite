"""Typed domain events emitted by the Water Grid module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.water_grid import WaterMeter


EVENT_CREATED = "water_grid.created"
EVENT_UPDATED = "water_grid.updated"
EVENT_DELETED = "water_grid.deleted"
EVENT_STATUS_CHANGED = "water_grid.status_changed"
EVENT_METRIC_ADVANCED = "water_grid.metric_advanced"
EVENT_BULK_CREATED = "water_grid.bulk_created"


def build_created_event(item: WaterMeter) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="water_grid",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: WaterMeter, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="water_grid",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="water_grid",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: WaterMeter, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="water_grid",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: WaterMeter, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="water_grid",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="water_grid",
        entity_id=None,
        payload={"count": count},
    )
