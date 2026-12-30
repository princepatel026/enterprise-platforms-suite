"""Typed domain events emitted by the Fraud Rules module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.fraud_rules import FraudRule


EVENT_CREATED = "fraud_rules.created"
EVENT_UPDATED = "fraud_rules.updated"
EVENT_DELETED = "fraud_rules.deleted"
EVENT_STATUS_CHANGED = "fraud_rules.status_changed"
EVENT_METRIC_ADVANCED = "fraud_rules.metric_advanced"
EVENT_BULK_CREATED = "fraud_rules.bulk_created"


def build_created_event(item: FraudRule) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="fraud_rules",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: FraudRule, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="fraud_rules",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="fraud_rules",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: FraudRule, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="fraud_rules",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: FraudRule, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="fraud_rules",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="fraud_rules",
        entity_id=None,
        payload={"count": count},
    )
