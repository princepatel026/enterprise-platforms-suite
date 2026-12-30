"""Typed domain events emitted by the Nursing Shifts module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.nursing_shifts import NursingShift


EVENT_CREATED = "nursing_shifts.created"
EVENT_UPDATED = "nursing_shifts.updated"
EVENT_DELETED = "nursing_shifts.deleted"
EVENT_STATUS_CHANGED = "nursing_shifts.status_changed"
EVENT_METRIC_ADVANCED = "nursing_shifts.metric_advanced"
EVENT_BULK_CREATED = "nursing_shifts.bulk_created"


def build_created_event(item: NursingShift) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="nursing_shifts",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: NursingShift, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="nursing_shifts",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="nursing_shifts",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: NursingShift, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="nursing_shifts",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: NursingShift, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="nursing_shifts",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="nursing_shifts",
        entity_id=None,
        payload={"count": count},
    )
