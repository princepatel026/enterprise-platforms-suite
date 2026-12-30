"""Typed domain events emitted by the Lab Sessions module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.labs import LabSession


EVENT_CREATED = "labs.created"
EVENT_UPDATED = "labs.updated"
EVENT_DELETED = "labs.deleted"
EVENT_STATUS_CHANGED = "labs.status_changed"
EVENT_METRIC_ADVANCED = "labs.metric_advanced"
EVENT_BULK_CREATED = "labs.bulk_created"


def build_created_event(item: LabSession) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="labs",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: LabSession, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="labs",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="labs",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: LabSession, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="labs",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: LabSession, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="labs",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="labs",
        entity_id=None,
        payload={"count": count},
    )
