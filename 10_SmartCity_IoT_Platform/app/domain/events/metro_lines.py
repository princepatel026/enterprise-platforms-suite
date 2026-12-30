"""Typed domain events emitted by the Metro Lines module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.metro_lines import MetroLine


EVENT_CREATED = "metro_lines.created"
EVENT_UPDATED = "metro_lines.updated"
EVENT_DELETED = "metro_lines.deleted"
EVENT_STATUS_CHANGED = "metro_lines.status_changed"
EVENT_METRIC_ADVANCED = "metro_lines.metric_advanced"
EVENT_BULK_CREATED = "metro_lines.bulk_created"


def build_created_event(item: MetroLine) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="metro_lines",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: MetroLine, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="metro_lines",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="metro_lines",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: MetroLine, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="metro_lines",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: MetroLine, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="metro_lines",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="metro_lines",
        entity_id=None,
        payload={"count": count},
    )
