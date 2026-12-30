"""Typed domain events emitted by the Laptops & Assets module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.assets import AssignedAsset


EVENT_CREATED = "assets.created"
EVENT_UPDATED = "assets.updated"
EVENT_DELETED = "assets.deleted"
EVENT_STATUS_CHANGED = "assets.status_changed"
EVENT_METRIC_ADVANCED = "assets.metric_advanced"
EVENT_BULK_CREATED = "assets.bulk_created"


def build_created_event(item: AssignedAsset) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="assets",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: AssignedAsset, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="assets",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="assets",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: AssignedAsset, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="assets",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: AssignedAsset, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="assets",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="assets",
        entity_id=None,
        payload={"count": count},
    )
