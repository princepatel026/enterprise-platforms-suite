"""Typed domain events emitted by the Hydration Tracker module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.hydration import HydrationLog


EVENT_CREATED = "hydration.created"
EVENT_UPDATED = "hydration.updated"
EVENT_DELETED = "hydration.deleted"
EVENT_STATUS_CHANGED = "hydration.status_changed"
EVENT_METRIC_ADVANCED = "hydration.metric_advanced"
EVENT_BULK_CREATED = "hydration.bulk_created"


def build_created_event(item: HydrationLog) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="hydration",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: HydrationLog, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="hydration",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="hydration",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: HydrationLog, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="hydration",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: HydrationLog, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="hydration",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.amount_ml, "target": item.daily_goal_ml},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="hydration",
        entity_id=None,
        payload={"count": count},
    )
