"""Typed domain events emitted by the SKU Variants module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.variants import ProductVariant


EVENT_CREATED = "variants.created"
EVENT_UPDATED = "variants.updated"
EVENT_DELETED = "variants.deleted"
EVENT_STATUS_CHANGED = "variants.status_changed"
EVENT_METRIC_ADVANCED = "variants.metric_advanced"
EVENT_BULK_CREATED = "variants.bulk_created"


def build_created_event(item: ProductVariant) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="variants",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: ProductVariant, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="variants",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="variants",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: ProductVariant, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="variants",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: ProductVariant, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="variants",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="variants",
        entity_id=None,
        payload={"count": count},
    )
