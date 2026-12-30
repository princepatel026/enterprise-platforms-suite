"""Typed domain events emitted by the Leave Requests module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.leaves import LeaveRequest


EVENT_CREATED = "leaves.created"
EVENT_UPDATED = "leaves.updated"
EVENT_DELETED = "leaves.deleted"
EVENT_STATUS_CHANGED = "leaves.status_changed"
EVENT_METRIC_ADVANCED = "leaves.metric_advanced"
EVENT_BULK_CREATED = "leaves.bulk_created"


def build_created_event(item: LeaveRequest) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="leaves",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: LeaveRequest, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="leaves",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="leaves",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: LeaveRequest, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="leaves",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: LeaveRequest, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="leaves",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="leaves",
        entity_id=None,
        payload={"count": count},
    )
