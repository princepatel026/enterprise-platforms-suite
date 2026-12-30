"""Typed domain events emitted by the Sleep Logger module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.sleep import SleepLog


EVENT_CREATED = "sleep.created"
EVENT_UPDATED = "sleep.updated"
EVENT_DELETED = "sleep.deleted"
EVENT_STATUS_CHANGED = "sleep.status_changed"
EVENT_METRIC_ADVANCED = "sleep.metric_advanced"
EVENT_BULK_CREATED = "sleep.bulk_created"


def build_created_event(item: SleepLog) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="sleep",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: SleepLog, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="sleep",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="sleep",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: SleepLog, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="sleep",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: SleepLog, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="sleep",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.duration_minutes, "target": item.target_minutes},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="sleep",
        entity_id=None,
        payload={"count": count},
    )
