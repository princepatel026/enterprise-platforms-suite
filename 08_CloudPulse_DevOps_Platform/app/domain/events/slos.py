"""Typed domain events emitted by the SLOs & Error Budgets module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.slos import SloObjective


EVENT_CREATED = "slos.created"
EVENT_UPDATED = "slos.updated"
EVENT_DELETED = "slos.deleted"
EVENT_STATUS_CHANGED = "slos.status_changed"
EVENT_METRIC_ADVANCED = "slos.metric_advanced"
EVENT_BULK_CREATED = "slos.bulk_created"


def build_created_event(item: SloObjective) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="slos",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: SloObjective, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="slos",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="slos",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: SloObjective, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="slos",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: SloObjective, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="slos",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="slos",
        entity_id=None,
        payload={"count": count},
    )
