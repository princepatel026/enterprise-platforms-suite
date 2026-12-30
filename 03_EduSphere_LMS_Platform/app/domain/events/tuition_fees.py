"""Typed domain events emitted by the Tuition Fees module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.tuition_fees import TuitionInvoice


EVENT_CREATED = "tuition_fees.created"
EVENT_UPDATED = "tuition_fees.updated"
EVENT_DELETED = "tuition_fees.deleted"
EVENT_STATUS_CHANGED = "tuition_fees.status_changed"
EVENT_METRIC_ADVANCED = "tuition_fees.metric_advanced"
EVENT_BULK_CREATED = "tuition_fees.bulk_created"


def build_created_event(item: TuitionInvoice) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="tuition_fees",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: TuitionInvoice, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="tuition_fees",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="tuition_fees",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: TuitionInvoice, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="tuition_fees",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: TuitionInvoice, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="tuition_fees",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="tuition_fees",
        entity_id=None,
        payload={"count": count},
    )
