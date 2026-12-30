"""Typed domain events emitted by the EV Chargers module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.ev_chargers import EvCharger


EVENT_CREATED = "ev_chargers.created"
EVENT_UPDATED = "ev_chargers.updated"
EVENT_DELETED = "ev_chargers.deleted"
EVENT_STATUS_CHANGED = "ev_chargers.status_changed"
EVENT_METRIC_ADVANCED = "ev_chargers.metric_advanced"
EVENT_BULK_CREATED = "ev_chargers.bulk_created"


def build_created_event(item: EvCharger) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="ev_chargers",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: EvCharger, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="ev_chargers",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="ev_chargers",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: EvCharger, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="ev_chargers",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: EvCharger, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="ev_chargers",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="ev_chargers",
        entity_id=None,
        payload={"count": count},
    )
