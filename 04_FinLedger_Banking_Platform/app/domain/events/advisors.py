"""Typed domain events emitted by the Advisors module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.advisors import AdvisorProfile


EVENT_CREATED = "advisors.created"
EVENT_UPDATED = "advisors.updated"
EVENT_DELETED = "advisors.deleted"
EVENT_STATUS_CHANGED = "advisors.status_changed"
EVENT_METRIC_ADVANCED = "advisors.metric_advanced"
EVENT_BULK_CREATED = "advisors.bulk_created"


def build_created_event(item: AdvisorProfile) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="advisors",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: AdvisorProfile, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="advisors",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="advisors",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: AdvisorProfile, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="advisors",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: AdvisorProfile, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="advisors",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="advisors",
        entity_id=None,
        payload={"count": count},
    )
