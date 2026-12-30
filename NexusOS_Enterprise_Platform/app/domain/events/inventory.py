"""Typed domain events emitted by the Inventory Registry module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.inventory import InventoryItem


EVENT_CREATED = "inventory.created"
EVENT_UPDATED = "inventory.updated"
EVENT_DELETED = "inventory.deleted"
EVENT_STATUS_CHANGED = "inventory.status_changed"
EVENT_METRIC_ADVANCED = "inventory.metric_advanced"
EVENT_BULK_CREATED = "inventory.bulk_created"


def build_created_event(item: InventoryItem) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="inventory",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: InventoryItem, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="inventory",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="inventory",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: InventoryItem, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="inventory",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: InventoryItem, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="inventory",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.quantity, "target": item.reorder_level},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="inventory",
        entity_id=None,
        payload={"count": count},
    )
