"""Typed domain events emitted by the Triage Queue module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.triage import TriageCase


EVENT_CREATED = "triage.created"
EVENT_UPDATED = "triage.updated"
EVENT_DELETED = "triage.deleted"
EVENT_STATUS_CHANGED = "triage.status_changed"
EVENT_METRIC_ADVANCED = "triage.metric_advanced"
EVENT_BULK_CREATED = "triage.bulk_created"


def build_created_event(item: TriageCase) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="triage",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: TriageCase, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="triage",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="triage",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: TriageCase, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="triage",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: TriageCase, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="triage",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="triage",
        entity_id=None,
        payload={"count": count},
    )
