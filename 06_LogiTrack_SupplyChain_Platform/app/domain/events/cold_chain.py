"""Typed domain events emitted by the Cold Chain module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.cold_chain import TempReading


EVENT_CREATED = "cold_chain.created"
EVENT_UPDATED = "cold_chain.updated"
EVENT_DELETED = "cold_chain.deleted"
EVENT_STATUS_CHANGED = "cold_chain.status_changed"
EVENT_METRIC_ADVANCED = "cold_chain.metric_advanced"
EVENT_BULK_CREATED = "cold_chain.bulk_created"


def build_created_event(item: TempReading) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="cold_chain",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: TempReading, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="cold_chain",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="cold_chain",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: TempReading, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="cold_chain",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: TempReading, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="cold_chain",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="cold_chain",
        entity_id=None,
        payload={"count": count},
    )
