"""Typed domain events emitted by the Access Reviews module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.access_reviews import AccessReview


EVENT_CREATED = "access_reviews.created"
EVENT_UPDATED = "access_reviews.updated"
EVENT_DELETED = "access_reviews.deleted"
EVENT_STATUS_CHANGED = "access_reviews.status_changed"
EVENT_METRIC_ADVANCED = "access_reviews.metric_advanced"
EVENT_BULK_CREATED = "access_reviews.bulk_created"


def build_created_event(item: AccessReview) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="access_reviews",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: AccessReview, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="access_reviews",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="access_reviews",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: AccessReview, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="access_reviews",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: AccessReview, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="access_reviews",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="access_reviews",
        entity_id=None,
        payload={"count": count},
    )
