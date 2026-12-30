"""Typed domain events emitted by the Load Balancers module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.load_balancers import LoadBalancer


EVENT_CREATED = "load_balancers.created"
EVENT_UPDATED = "load_balancers.updated"
EVENT_DELETED = "load_balancers.deleted"
EVENT_STATUS_CHANGED = "load_balancers.status_changed"
EVENT_METRIC_ADVANCED = "load_balancers.metric_advanced"
EVENT_BULK_CREATED = "load_balancers.bulk_created"


def build_created_event(item: LoadBalancer) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="load_balancers",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: LoadBalancer, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="load_balancers",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="load_balancers",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: LoadBalancer, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="load_balancers",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: LoadBalancer, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="load_balancers",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="load_balancers",
        entity_id=None,
        payload={"count": count},
    )
