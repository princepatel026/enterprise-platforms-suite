"""Typed domain events emitted by the API Key Audits module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.api_keys import ApiKeyAudit


EVENT_CREATED = "api_keys.created"
EVENT_UPDATED = "api_keys.updated"
EVENT_DELETED = "api_keys.deleted"
EVENT_STATUS_CHANGED = "api_keys.status_changed"
EVENT_METRIC_ADVANCED = "api_keys.metric_advanced"
EVENT_BULK_CREATED = "api_keys.bulk_created"


def build_created_event(item: ApiKeyAudit) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="api_keys",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: ApiKeyAudit, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="api_keys",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="api_keys",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: ApiKeyAudit, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="api_keys",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: ApiKeyAudit, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="api_keys",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="api_keys",
        entity_id=None,
        payload={"count": count},
    )
