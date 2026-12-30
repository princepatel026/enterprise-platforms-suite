"""Typed domain events emitted by the Lab Results module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.lab_results import LabResult


EVENT_CREATED = "lab_results.created"
EVENT_UPDATED = "lab_results.updated"
EVENT_DELETED = "lab_results.deleted"
EVENT_STATUS_CHANGED = "lab_results.status_changed"
EVENT_METRIC_ADVANCED = "lab_results.metric_advanced"
EVENT_BULK_CREATED = "lab_results.bulk_created"


def build_created_event(item: LabResult) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="lab_results",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: LabResult, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="lab_results",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="lab_results",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: LabResult, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="lab_results",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: LabResult, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="lab_results",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="lab_results",
        entity_id=None,
        payload={"count": count},
    )
