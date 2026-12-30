"""Typed domain events emitted by the Pharmacy Stock module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.pharmacy_stock import PharmacyItem


EVENT_CREATED = "pharmacy_stock.created"
EVENT_UPDATED = "pharmacy_stock.updated"
EVENT_DELETED = "pharmacy_stock.deleted"
EVENT_STATUS_CHANGED = "pharmacy_stock.status_changed"
EVENT_METRIC_ADVANCED = "pharmacy_stock.metric_advanced"
EVENT_BULK_CREATED = "pharmacy_stock.bulk_created"


def build_created_event(item: PharmacyItem) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="pharmacy_stock",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: PharmacyItem, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="pharmacy_stock",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="pharmacy_stock",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: PharmacyItem, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="pharmacy_stock",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: PharmacyItem, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="pharmacy_stock",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="pharmacy_stock",
        entity_id=None,
        payload={"count": count},
    )
