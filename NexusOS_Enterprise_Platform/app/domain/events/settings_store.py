"""Typed domain events emitted by the Workspace Settings module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.settings_store import WorkspaceSetting


EVENT_CREATED = "settings_store.created"
EVENT_UPDATED = "settings_store.updated"
EVENT_DELETED = "settings_store.deleted"
EVENT_STATUS_CHANGED = "settings_store.status_changed"
EVENT_METRIC_ADVANCED = "settings_store.metric_advanced"
EVENT_BULK_CREATED = "settings_store.bulk_created"


def build_created_event(item: WorkspaceSetting) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="settings_store",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: WorkspaceSetting, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="settings_store",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="settings_store",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: WorkspaceSetting, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="settings_store",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: WorkspaceSetting, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="settings_store",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.version_num, "target": item.rollout_pct},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="settings_store",
        entity_id=None,
        payload={"count": count},
    )
