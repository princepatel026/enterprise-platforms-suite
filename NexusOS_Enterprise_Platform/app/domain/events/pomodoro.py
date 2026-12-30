"""Typed domain events emitted by the Pomodoro Focus Sessions module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.pomodoro import FocusSession


EVENT_CREATED = "pomodoro.created"
EVENT_UPDATED = "pomodoro.updated"
EVENT_DELETED = "pomodoro.deleted"
EVENT_STATUS_CHANGED = "pomodoro.status_changed"
EVENT_METRIC_ADVANCED = "pomodoro.metric_advanced"
EVENT_BULK_CREATED = "pomodoro.bulk_created"


def build_created_event(item: FocusSession) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="pomodoro",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: FocusSession, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="pomodoro",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="pomodoro",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: FocusSession, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="pomodoro",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: FocusSession, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="pomodoro",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.duration_minutes, "target": item.target_minutes},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="pomodoro",
        entity_id=None,
        payload={"count": count},
    )
