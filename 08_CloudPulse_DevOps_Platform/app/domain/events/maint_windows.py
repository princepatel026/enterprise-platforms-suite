"""Typed domain events emitted by the Maintenance module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.maint_windows import MaintWindow


EVENT_CREATED = "maint_windows.created"
EVENT_UPDATED = "maint_windows.updated"
EVENT_DELETED = "maint_windows.deleted"
EVENT_STATUS_CHANGED = "maint_windows.status_changed"
EVENT_METRIC_ADVANCED = "maint_windows.metric_advanced"
EVENT_BULK_CREATED = "maint_windows.bulk_created"


def build_created_event(item: MaintWindow) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="maint_windows",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: MaintWindow, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="maint_windows",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="maint_windows",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: MaintWindow, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="maint_windows",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: MaintWindow, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="maint_windows",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="maint_windows",
        entity_id=None,
        payload={"count": count},
    )
