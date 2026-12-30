"""Typed domain events emitted by the Support Helpdesk module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.tickets import SupportTicket


EVENT_CREATED = "tickets.created"
EVENT_UPDATED = "tickets.updated"
EVENT_DELETED = "tickets.deleted"
EVENT_STATUS_CHANGED = "tickets.status_changed"
EVENT_METRIC_ADVANCED = "tickets.metric_advanced"
EVENT_BULK_CREATED = "tickets.bulk_created"


def build_created_event(item: SupportTicket) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="tickets",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: SupportTicket, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="tickets",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="tickets",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: SupportTicket, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="tickets",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: SupportTicket, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="tickets",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.response_minutes, "target": item.sla_minutes},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="tickets",
        entity_id=None,
        payload={"count": count},
    )
