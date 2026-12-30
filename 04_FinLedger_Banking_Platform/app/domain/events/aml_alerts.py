"""Typed domain events emitted by the AML Alerts module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.aml_alerts import AmlAlert


EVENT_CREATED = "aml_alerts.created"
EVENT_UPDATED = "aml_alerts.updated"
EVENT_DELETED = "aml_alerts.deleted"
EVENT_STATUS_CHANGED = "aml_alerts.status_changed"
EVENT_METRIC_ADVANCED = "aml_alerts.metric_advanced"
EVENT_BULK_CREATED = "aml_alerts.bulk_created"


def build_created_event(item: AmlAlert) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="aml_alerts",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: AmlAlert, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="aml_alerts",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="aml_alerts",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: AmlAlert, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="aml_alerts",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: AmlAlert, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="aml_alerts",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="aml_alerts",
        entity_id=None,
        payload={"count": count},
    )
