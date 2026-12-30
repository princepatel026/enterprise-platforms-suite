"""Typed domain events emitted by the IAM Roles module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.iam_roles import AccessRole


EVENT_CREATED = "iam_roles.created"
EVENT_UPDATED = "iam_roles.updated"
EVENT_DELETED = "iam_roles.deleted"
EVENT_STATUS_CHANGED = "iam_roles.status_changed"
EVENT_METRIC_ADVANCED = "iam_roles.metric_advanced"
EVENT_BULK_CREATED = "iam_roles.bulk_created"


def build_created_event(item: AccessRole) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="iam_roles",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: AccessRole, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="iam_roles",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="iam_roles",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: AccessRole, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="iam_roles",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: AccessRole, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="iam_roles",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="iam_roles",
        entity_id=None,
        payload={"count": count},
    )
