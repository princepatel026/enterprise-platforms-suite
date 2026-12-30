"""Typed domain events emitted by the Incident Response Log module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.incidents import IncidentRecord


EVENT_CREATED = "incidents.created"
EVENT_UPDATED = "incidents.updated"
EVENT_DELETED = "incidents.deleted"
EVENT_STATUS_CHANGED = "incidents.status_changed"
EVENT_METRIC_ADVANCED = "incidents.metric_advanced"
EVENT_BULK_CREATED = "incidents.bulk_created"


def build_created_event(item: IncidentRecord) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="incidents",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: IncidentRecord, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="incidents",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="incidents",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: IncidentRecord, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="incidents",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: IncidentRecord, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="incidents",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.mttr_minutes, "target": item.sla_minutes},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="incidents",
        entity_id=None,
        payload={"count": count},
    )
