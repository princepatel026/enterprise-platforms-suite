"""Typed domain events emitted by the Consent Forms module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.consent_forms import ConsentForm


EVENT_CREATED = "consent_forms.created"
EVENT_UPDATED = "consent_forms.updated"
EVENT_DELETED = "consent_forms.deleted"
EVENT_STATUS_CHANGED = "consent_forms.status_changed"
EVENT_METRIC_ADVANCED = "consent_forms.metric_advanced"
EVENT_BULK_CREATED = "consent_forms.bulk_created"


def build_created_event(item: ConsentForm) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="consent_forms",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: ConsentForm, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="consent_forms",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="consent_forms",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: ConsentForm, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="consent_forms",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: ConsentForm, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="consent_forms",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="consent_forms",
        entity_id=None,
        payload={"count": count},
    )
