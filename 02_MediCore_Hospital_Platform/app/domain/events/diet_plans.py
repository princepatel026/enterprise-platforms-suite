"""Typed domain events emitted by the Diet Plans module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.diet_plans import DietOrder


EVENT_CREATED = "diet_plans.created"
EVENT_UPDATED = "diet_plans.updated"
EVENT_DELETED = "diet_plans.deleted"
EVENT_STATUS_CHANGED = "diet_plans.status_changed"
EVENT_METRIC_ADVANCED = "diet_plans.metric_advanced"
EVENT_BULK_CREATED = "diet_plans.bulk_created"


def build_created_event(item: DietOrder) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="diet_plans",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: DietOrder, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="diet_plans",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="diet_plans",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: DietOrder, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="diet_plans",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: DietOrder, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="diet_plans",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="diet_plans",
        entity_id=None,
        payload={"count": count},
    )
