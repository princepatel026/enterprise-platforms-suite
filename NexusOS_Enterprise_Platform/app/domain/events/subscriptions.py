"""Typed domain events emitted by the Subscription Tracker module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.subscriptions import Subscription


EVENT_CREATED = "subscriptions.created"
EVENT_UPDATED = "subscriptions.updated"
EVENT_DELETED = "subscriptions.deleted"
EVENT_STATUS_CHANGED = "subscriptions.status_changed"
EVENT_METRIC_ADVANCED = "subscriptions.metric_advanced"
EVENT_BULK_CREATED = "subscriptions.bulk_created"


def build_created_event(item: Subscription) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="subscriptions",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: Subscription, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="subscriptions",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="subscriptions",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: Subscription, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="subscriptions",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: Subscription, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="subscriptions",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.monthly_cents, "target": item.renewal_day},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="subscriptions",
        entity_id=None,
        payload={"count": count},
    )
