"""Typed domain events emitted by the Poll & Voting Tracker module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.polls import PollRecord


EVENT_CREATED = "polls.created"
EVENT_UPDATED = "polls.updated"
EVENT_DELETED = "polls.deleted"
EVENT_STATUS_CHANGED = "polls.status_changed"
EVENT_METRIC_ADVANCED = "polls.metric_advanced"
EVENT_BULK_CREATED = "polls.bulk_created"


def build_created_event(item: PollRecord) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="polls",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: PollRecord, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="polls",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="polls",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: PollRecord, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="polls",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: PollRecord, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="polls",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.votes_cast, "target": item.target_votes},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="polls",
        entity_id=None,
        payload={"count": count},
    )
