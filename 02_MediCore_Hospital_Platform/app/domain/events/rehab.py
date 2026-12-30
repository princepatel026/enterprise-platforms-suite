"""Typed domain events emitted by the Rehab Therapy module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.rehab import RehabSession


EVENT_CREATED = "rehab.created"
EVENT_UPDATED = "rehab.updated"
EVENT_DELETED = "rehab.deleted"
EVENT_STATUS_CHANGED = "rehab.status_changed"
EVENT_METRIC_ADVANCED = "rehab.metric_advanced"
EVENT_BULK_CREATED = "rehab.bulk_created"


def build_created_event(item: RehabSession) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="rehab",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: RehabSession, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="rehab",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="rehab",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: RehabSession, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="rehab",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: RehabSession, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="rehab",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="rehab",
        entity_id=None,
        payload={"count": count},
    )
