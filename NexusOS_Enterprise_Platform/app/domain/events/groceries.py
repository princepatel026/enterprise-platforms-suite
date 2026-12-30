"""Typed domain events emitted by the Grocery List module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.groceries import GroceryItem


EVENT_CREATED = "groceries.created"
EVENT_UPDATED = "groceries.updated"
EVENT_DELETED = "groceries.deleted"
EVENT_STATUS_CHANGED = "groceries.status_changed"
EVENT_METRIC_ADVANCED = "groceries.metric_advanced"
EVENT_BULK_CREATED = "groceries.bulk_created"


def build_created_event(item: GroceryItem) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="groceries",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: GroceryItem, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="groceries",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="groceries",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: GroceryItem, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="groceries",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: GroceryItem, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="groceries",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.quantity, "target": item.target_quantity},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="groceries",
        entity_id=None,
        payload={"count": count},
    )
