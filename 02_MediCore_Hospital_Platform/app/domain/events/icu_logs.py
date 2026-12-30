"""Typed domain events emitted by the ICU Logs module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.icu_logs import IcuObservation


EVENT_CREATED = "icu_logs.created"
EVENT_UPDATED = "icu_logs.updated"
EVENT_DELETED = "icu_logs.deleted"
EVENT_STATUS_CHANGED = "icu_logs.status_changed"
EVENT_METRIC_ADVANCED = "icu_logs.metric_advanced"
EVENT_BULK_CREATED = "icu_logs.bulk_created"


def build_created_event(item: IcuObservation) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="icu_logs",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: IcuObservation, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="icu_logs",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="icu_logs",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: IcuObservation, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="icu_logs",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: IcuObservation, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="icu_logs",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="icu_logs",
        entity_id=None,
        payload={"count": count},
    )
