"""Typed domain events emitted by the Config Maps module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.config_maps import ConfigEntry


EVENT_CREATED = "config_maps.created"
EVENT_UPDATED = "config_maps.updated"
EVENT_DELETED = "config_maps.deleted"
EVENT_STATUS_CHANGED = "config_maps.status_changed"
EVENT_METRIC_ADVANCED = "config_maps.metric_advanced"
EVENT_BULK_CREATED = "config_maps.bulk_created"


def build_created_event(item: ConfigEntry) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="config_maps",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: ConfigEntry, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="config_maps",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="config_maps",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: ConfigEntry, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="config_maps",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: ConfigEntry, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="config_maps",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="config_maps",
        entity_id=None,
        payload={"count": count},
    )
