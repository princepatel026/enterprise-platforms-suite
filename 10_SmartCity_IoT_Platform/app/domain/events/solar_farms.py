"""Typed domain events emitted by the Solar Arrays module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.solar_farms import SolarArray


EVENT_CREATED = "solar_farms.created"
EVENT_UPDATED = "solar_farms.updated"
EVENT_DELETED = "solar_farms.deleted"
EVENT_STATUS_CHANGED = "solar_farms.status_changed"
EVENT_METRIC_ADVANCED = "solar_farms.metric_advanced"
EVENT_BULK_CREATED = "solar_farms.bulk_created"


def build_created_event(item: SolarArray) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="solar_farms",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: SolarArray, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="solar_farms",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="solar_farms",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: SolarArray, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="solar_farms",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: SolarArray, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="solar_farms",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="solar_farms",
        entity_id=None,
        payload={"count": count},
    )
