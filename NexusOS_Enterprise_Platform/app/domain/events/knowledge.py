"""Typed domain events emitted by the Knowledge Base module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.knowledge import Article


EVENT_CREATED = "knowledge.created"
EVENT_UPDATED = "knowledge.updated"
EVENT_DELETED = "knowledge.deleted"
EVENT_STATUS_CHANGED = "knowledge.status_changed"
EVENT_METRIC_ADVANCED = "knowledge.metric_advanced"
EVENT_BULK_CREATED = "knowledge.bulk_created"


def build_created_event(item: Article) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="knowledge",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: Article, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="knowledge",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="knowledge",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: Article, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="knowledge",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: Article, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="knowledge",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.view_count, "target": item.target_views},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="knowledge",
        entity_id=None,
        payload={"count": count},
    )
