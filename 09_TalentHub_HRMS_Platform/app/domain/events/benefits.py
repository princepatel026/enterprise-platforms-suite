"""Typed domain events emitted by the Benefit Plans module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.benefits import BenefitPlan


EVENT_CREATED = "benefits.created"
EVENT_UPDATED = "benefits.updated"
EVENT_DELETED = "benefits.deleted"
EVENT_STATUS_CHANGED = "benefits.status_changed"
EVENT_METRIC_ADVANCED = "benefits.metric_advanced"
EVENT_BULK_CREATED = "benefits.bulk_created"


def build_created_event(item: BenefitPlan) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="benefits",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: BenefitPlan, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="benefits",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="benefits",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: BenefitPlan, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="benefits",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: BenefitPlan, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="benefits",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="benefits",
        entity_id=None,
        payload={"count": count},
    )
