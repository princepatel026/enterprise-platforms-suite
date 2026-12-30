"""Typed domain events emitted by the Product Q&A module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.questions import ProductQa


EVENT_CREATED = "questions.created"
EVENT_UPDATED = "questions.updated"
EVENT_DELETED = "questions.deleted"
EVENT_STATUS_CHANGED = "questions.status_changed"
EVENT_METRIC_ADVANCED = "questions.metric_advanced"
EVENT_BULK_CREATED = "questions.bulk_created"


def build_created_event(item: ProductQa) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="questions",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: ProductQa, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="questions",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="questions",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: ProductQa, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="questions",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: ProductQa, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="questions",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="questions",
        entity_id=None,
        payload={"count": count},
    )
