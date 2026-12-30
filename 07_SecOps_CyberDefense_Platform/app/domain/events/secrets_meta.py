"""Typed domain events emitted by the Secrets Vault module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.secrets_meta import SecretMetadata


EVENT_CREATED = "secrets_meta.created"
EVENT_UPDATED = "secrets_meta.updated"
EVENT_DELETED = "secrets_meta.deleted"
EVENT_STATUS_CHANGED = "secrets_meta.status_changed"
EVENT_METRIC_ADVANCED = "secrets_meta.metric_advanced"
EVENT_BULK_CREATED = "secrets_meta.bulk_created"


def build_created_event(item: SecretMetadata) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="secrets_meta",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: SecretMetadata, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="secrets_meta",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="secrets_meta",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: SecretMetadata, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="secrets_meta",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: SecretMetadata, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="secrets_meta",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="secrets_meta",
        entity_id=None,
        payload={"count": count},
    )
