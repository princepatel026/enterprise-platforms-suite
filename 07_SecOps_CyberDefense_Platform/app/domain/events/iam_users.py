"""Typed domain events emitted by the IAM Identities module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.iam_users import IdentityRecord


EVENT_CREATED = "iam_users.created"
EVENT_UPDATED = "iam_users.updated"
EVENT_DELETED = "iam_users.deleted"
EVENT_STATUS_CHANGED = "iam_users.status_changed"
EVENT_METRIC_ADVANCED = "iam_users.metric_advanced"
EVENT_BULK_CREATED = "iam_users.bulk_created"


def build_created_event(item: IdentityRecord) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="iam_users",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: IdentityRecord, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="iam_users",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="iam_users",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: IdentityRecord, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="iam_users",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: IdentityRecord, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="iam_users",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="iam_users",
        entity_id=None,
        payload={"count": count},
    )
