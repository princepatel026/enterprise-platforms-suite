"""Typed domain events emitted by the Storage Buckets module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.buckets import ObjectBucket


EVENT_CREATED = "buckets.created"
EVENT_UPDATED = "buckets.updated"
EVENT_DELETED = "buckets.deleted"
EVENT_STATUS_CHANGED = "buckets.status_changed"
EVENT_METRIC_ADVANCED = "buckets.metric_advanced"
EVENT_BULK_CREATED = "buckets.bulk_created"


def build_created_event(item: ObjectBucket) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="buckets",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: ObjectBucket, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="buckets",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="buckets",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: ObjectBucket, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="buckets",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: ObjectBucket, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="buckets",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="buckets",
        entity_id=None,
        payload={"count": count},
    )
