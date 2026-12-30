"""Typed domain events emitted by the Time Blocking Calendar module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.calendar import TimeBlock


EVENT_CREATED = "calendar.created"
EVENT_UPDATED = "calendar.updated"
EVENT_DELETED = "calendar.deleted"
EVENT_STATUS_CHANGED = "calendar.status_changed"
EVENT_METRIC_ADVANCED = "calendar.metric_advanced"
EVENT_BULK_CREATED = "calendar.bulk_created"


def build_created_event(item: TimeBlock) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="calendar",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: TimeBlock, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="calendar",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="calendar",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: TimeBlock, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="calendar",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: TimeBlock, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="calendar",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.duration_minutes, "target": item.planned_minutes},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="calendar",
        entity_id=None,
        payload={"count": count},
    )
