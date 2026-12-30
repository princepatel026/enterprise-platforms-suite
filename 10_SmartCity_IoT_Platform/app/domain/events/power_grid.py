"""Typed domain events emitted by the Power Grid module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.power_grid import GridSubstation


EVENT_CREATED = "power_grid.created"
EVENT_UPDATED = "power_grid.updated"
EVENT_DELETED = "power_grid.deleted"
EVENT_STATUS_CHANGED = "power_grid.status_changed"
EVENT_METRIC_ADVANCED = "power_grid.metric_advanced"
EVENT_BULK_CREATED = "power_grid.bulk_created"


def build_created_event(item: GridSubstation) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="power_grid",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: GridSubstation, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="power_grid",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="power_grid",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: GridSubstation, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="power_grid",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: GridSubstation, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="power_grid",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="power_grid",
        entity_id=None,
        payload={"count": count},
    )
