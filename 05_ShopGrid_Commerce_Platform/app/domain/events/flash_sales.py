"""Typed domain events emitted by the Flash Sales module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.flash_sales import FlashSale


EVENT_CREATED = "flash_sales.created"
EVENT_UPDATED = "flash_sales.updated"
EVENT_DELETED = "flash_sales.deleted"
EVENT_STATUS_CHANGED = "flash_sales.status_changed"
EVENT_METRIC_ADVANCED = "flash_sales.metric_advanced"
EVENT_BULK_CREATED = "flash_sales.bulk_created"


def build_created_event(item: FlashSale) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="flash_sales",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: FlashSale, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="flash_sales",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="flash_sales",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: FlashSale, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="flash_sales",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: FlashSale, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="flash_sales",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="flash_sales",
        entity_id=None,
        payload={"count": count},
    )
