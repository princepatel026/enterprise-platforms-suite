"""Typed domain events emitted by the Uptime Monitor module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.uptime_checks import UptimeCheck


EVENT_CREATED = "uptime_checks.created"
EVENT_UPDATED = "uptime_checks.updated"
EVENT_DELETED = "uptime_checks.deleted"
EVENT_STATUS_CHANGED = "uptime_checks.status_changed"
EVENT_METRIC_ADVANCED = "uptime_checks.metric_advanced"
EVENT_BULK_CREATED = "uptime_checks.bulk_created"


def build_created_event(item: UptimeCheck) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="uptime_checks",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: UptimeCheck, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="uptime_checks",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="uptime_checks",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: UptimeCheck, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="uptime_checks",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: UptimeCheck, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="uptime_checks",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.latency_ms, "target": item.sla_ms},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="uptime_checks",
        entity_id=None,
        payload={"count": count},
    )
