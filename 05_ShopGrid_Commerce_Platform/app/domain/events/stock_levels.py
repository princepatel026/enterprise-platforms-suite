"""Typed domain events emitted by the Stock Levels module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.stock_levels import StockBalance


EVENT_CREATED = "stock_levels.created"
EVENT_UPDATED = "stock_levels.updated"
EVENT_DELETED = "stock_levels.deleted"
EVENT_STATUS_CHANGED = "stock_levels.status_changed"
EVENT_METRIC_ADVANCED = "stock_levels.metric_advanced"
EVENT_BULK_CREATED = "stock_levels.bulk_created"


def build_created_event(item: StockBalance) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="stock_levels",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: StockBalance, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="stock_levels",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="stock_levels",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: StockBalance, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="stock_levels",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: StockBalance, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="stock_levels",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="stock_levels",
        entity_id=None,
        payload={"count": count},
    )
