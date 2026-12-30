"""Typed domain events emitted by the Credit Checks module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.credit_scores import CreditCheck


EVENT_CREATED = "credit_scores.created"
EVENT_UPDATED = "credit_scores.updated"
EVENT_DELETED = "credit_scores.deleted"
EVENT_STATUS_CHANGED = "credit_scores.status_changed"
EVENT_METRIC_ADVANCED = "credit_scores.metric_advanced"
EVENT_BULK_CREATED = "credit_scores.bulk_created"


def build_created_event(item: CreditCheck) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="credit_scores",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: CreditCheck, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="credit_scores",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="credit_scores",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: CreditCheck, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="credit_scores",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: CreditCheck, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="credit_scores",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="credit_scores",
        entity_id=None,
        payload={"count": count},
    )
