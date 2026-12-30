"""Typed domain events emitted by the Purchase Orders module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.purchase_orders import PurchaseOrder


EVENT_CREATED = "purchase_orders.created"
EVENT_UPDATED = "purchase_orders.updated"
EVENT_DELETED = "purchase_orders.deleted"
EVENT_STATUS_CHANGED = "purchase_orders.status_changed"
EVENT_METRIC_ADVANCED = "purchase_orders.metric_advanced"
EVENT_BULK_CREATED = "purchase_orders.bulk_created"


def build_created_event(item: PurchaseOrder) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="purchase_orders",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: PurchaseOrder, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="purchase_orders",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="purchase_orders",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: PurchaseOrder, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="purchase_orders",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: PurchaseOrder, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="purchase_orders",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="purchase_orders",
        entity_id=None,
        payload={"count": count},
    )
