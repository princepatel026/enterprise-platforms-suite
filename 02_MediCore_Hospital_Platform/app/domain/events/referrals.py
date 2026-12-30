"""Typed domain events emitted by the Referrals module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.referrals import ReferralCase


EVENT_CREATED = "referrals.created"
EVENT_UPDATED = "referrals.updated"
EVENT_DELETED = "referrals.deleted"
EVENT_STATUS_CHANGED = "referrals.status_changed"
EVENT_METRIC_ADVANCED = "referrals.metric_advanced"
EVENT_BULK_CREATED = "referrals.bulk_created"


def build_created_event(item: ReferralCase) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="referrals",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: ReferralCase, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="referrals",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="referrals",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: ReferralCase, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="referrals",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: ReferralCase, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="referrals",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="referrals",
        entity_id=None,
        payload={"count": count},
    )
