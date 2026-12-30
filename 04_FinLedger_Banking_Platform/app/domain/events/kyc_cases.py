"""Typed domain events emitted by the KYC Verification module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.kyc_cases import KycCase


EVENT_CREATED = "kyc_cases.created"
EVENT_UPDATED = "kyc_cases.updated"
EVENT_DELETED = "kyc_cases.deleted"
EVENT_STATUS_CHANGED = "kyc_cases.status_changed"
EVENT_METRIC_ADVANCED = "kyc_cases.metric_advanced"
EVENT_BULK_CREATED = "kyc_cases.bulk_created"


def build_created_event(item: KycCase) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="kyc_cases",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: KycCase, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="kyc_cases",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="kyc_cases",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: KycCase, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="kyc_cases",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: KycCase, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="kyc_cases",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="kyc_cases",
        entity_id=None,
        payload={"count": count},
    )
