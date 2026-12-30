"""Typed domain events emitted by the Playbooks module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.playbooks import ResponsePlaybook


EVENT_CREATED = "playbooks.created"
EVENT_UPDATED = "playbooks.updated"
EVENT_DELETED = "playbooks.deleted"
EVENT_STATUS_CHANGED = "playbooks.status_changed"
EVENT_METRIC_ADVANCED = "playbooks.metric_advanced"
EVENT_BULK_CREATED = "playbooks.bulk_created"


def build_created_event(item: ResponsePlaybook) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="playbooks",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: ResponsePlaybook, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="playbooks",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="playbooks",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: ResponsePlaybook, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="playbooks",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: ResponsePlaybook, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="playbooks",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="playbooks",
        entity_id=None,
        payload={"count": count},
    )
