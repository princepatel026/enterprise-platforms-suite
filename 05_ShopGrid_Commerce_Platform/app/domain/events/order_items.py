"""Typed domain events emitted by the Order Lines module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.order_items import OrderLine


EVENT_CREATED = "order_items.created"
EVENT_UPDATED = "order_items.updated"
EVENT_DELETED = "order_items.deleted"
EVENT_STATUS_CHANGED = "order_items.status_changed"
EVENT_METRIC_ADVANCED = "order_items.metric_advanced"
EVENT_BULK_CREATED = "order_items.bulk_created"


def build_created_event(item: OrderLine) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="order_items",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: OrderLine, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="order_items",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="order_items",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: OrderLine, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="order_items",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: OrderLine, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="order_items",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="order_items",
        entity_id=None,
        payload={"count": count},
    )
