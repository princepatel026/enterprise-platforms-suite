"""Typed domain events emitted by the Plant Care Schedule module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.plants import PlantCare


EVENT_CREATED = "plants.created"
EVENT_UPDATED = "plants.updated"
EVENT_DELETED = "plants.deleted"
EVENT_STATUS_CHANGED = "plants.status_changed"
EVENT_METRIC_ADVANCED = "plants.metric_advanced"
EVENT_BULK_CREATED = "plants.bulk_created"


def build_created_event(item: PlantCare) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="plants",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: PlantCare, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="plants",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="plants",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: PlantCare, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="plants",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: PlantCare, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="plants",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.days_since_water, "target": item.interval_days},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="plants",
        entity_id=None,
        payload={"count": count},
    )
