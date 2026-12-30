"""Typed domain events emitted by the Log Sources module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.log_sources import LogSource


EVENT_CREATED = "log_sources.created"
EVENT_UPDATED = "log_sources.updated"
EVENT_DELETED = "log_sources.deleted"
EVENT_STATUS_CHANGED = "log_sources.status_changed"
EVENT_METRIC_ADVANCED = "log_sources.metric_advanced"
EVENT_BULK_CREATED = "log_sources.bulk_created"


def build_created_event(item: LogSource) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="log_sources",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: LogSource, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="log_sources",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="log_sources",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: LogSource, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="log_sources",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: LogSource, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="log_sources",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="log_sources",
        entity_id=None,
        payload={"count": count},
    )
