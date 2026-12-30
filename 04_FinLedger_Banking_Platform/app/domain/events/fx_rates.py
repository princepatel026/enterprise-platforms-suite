"""Typed domain events emitted by the FX Rates module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.fx_rates import FxRateQuote


EVENT_CREATED = "fx_rates.created"
EVENT_UPDATED = "fx_rates.updated"
EVENT_DELETED = "fx_rates.deleted"
EVENT_STATUS_CHANGED = "fx_rates.status_changed"
EVENT_METRIC_ADVANCED = "fx_rates.metric_advanced"
EVENT_BULK_CREATED = "fx_rates.bulk_created"


def build_created_event(item: FxRateQuote) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="fx_rates",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: FxRateQuote, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="fx_rates",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="fx_rates",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: FxRateQuote, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="fx_rates",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: FxRateQuote, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="fx_rates",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="fx_rates",
        entity_id=None,
        payload={"count": count},
    )
