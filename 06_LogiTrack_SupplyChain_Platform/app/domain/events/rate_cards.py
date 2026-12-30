"""Typed domain events emitted by the Rate Cards module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.rate_cards import RateCard


EVENT_CREATED = "rate_cards.created"
EVENT_UPDATED = "rate_cards.updated"
EVENT_DELETED = "rate_cards.deleted"
EVENT_STATUS_CHANGED = "rate_cards.status_changed"
EVENT_METRIC_ADVANCED = "rate_cards.metric_advanced"
EVENT_BULK_CREATED = "rate_cards.bulk_created"


def build_created_event(item: RateCard) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="rate_cards",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: RateCard, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="rate_cards",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="rate_cards",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: RateCard, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="rate_cards",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: RateCard, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="rate_cards",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="rate_cards",
        entity_id=None,
        payload={"count": count},
    )
