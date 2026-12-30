"""Typed domain events emitted by the Authorized Scans module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.scans import AuthorizedScan


EVENT_CREATED = "scans.created"
EVENT_UPDATED = "scans.updated"
EVENT_DELETED = "scans.deleted"
EVENT_STATUS_CHANGED = "scans.status_changed"
EVENT_METRIC_ADVANCED = "scans.metric_advanced"
EVENT_BULK_CREATED = "scans.bulk_created"


def build_created_event(item: AuthorizedScan) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="scans",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: AuthorizedScan, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="scans",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="scans",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: AuthorizedScan, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="scans",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: AuthorizedScan, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="scans",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="scans",
        entity_id=None,
        payload={"count": count},
    )
