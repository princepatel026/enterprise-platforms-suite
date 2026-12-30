"""Typed domain events emitted by the Affiliates module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.affiliates import AffiliateLink


EVENT_CREATED = "affiliates.created"
EVENT_UPDATED = "affiliates.updated"
EVENT_DELETED = "affiliates.deleted"
EVENT_STATUS_CHANGED = "affiliates.status_changed"
EVENT_METRIC_ADVANCED = "affiliates.metric_advanced"
EVENT_BULK_CREATED = "affiliates.bulk_created"


def build_created_event(item: AffiliateLink) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="affiliates",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: AffiliateLink, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="affiliates",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="affiliates",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: AffiliateLink, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="affiliates",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: AffiliateLink, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="affiliates",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="affiliates",
        entity_id=None,
        payload={"count": count},
    )
