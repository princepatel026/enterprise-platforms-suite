"""Typed domain events emitted by the Requisitions module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.requisitions import JobRequisition


EVENT_CREATED = "requisitions.created"
EVENT_UPDATED = "requisitions.updated"
EVENT_DELETED = "requisitions.deleted"
EVENT_STATUS_CHANGED = "requisitions.status_changed"
EVENT_METRIC_ADVANCED = "requisitions.metric_advanced"
EVENT_BULK_CREATED = "requisitions.bulk_created"


def build_created_event(item: JobRequisition) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="requisitions",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: JobRequisition, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="requisitions",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="requisitions",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: JobRequisition, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="requisitions",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: JobRequisition, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="requisitions",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="requisitions",
        entity_id=None,
        payload={"count": count},
    )
