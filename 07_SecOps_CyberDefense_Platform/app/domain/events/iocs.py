"""Typed domain events emitted by the IOC Feeds module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.iocs import IndicatorIoc


EVENT_CREATED = "iocs.created"
EVENT_UPDATED = "iocs.updated"
EVENT_DELETED = "iocs.deleted"
EVENT_STATUS_CHANGED = "iocs.status_changed"
EVENT_METRIC_ADVANCED = "iocs.metric_advanced"
EVENT_BULK_CREATED = "iocs.bulk_created"


def build_created_event(item: IndicatorIoc) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="iocs",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: IndicatorIoc, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="iocs",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="iocs",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: IndicatorIoc, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="iocs",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: IndicatorIoc, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="iocs",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="iocs",
        entity_id=None,
        payload={"count": count},
    )
