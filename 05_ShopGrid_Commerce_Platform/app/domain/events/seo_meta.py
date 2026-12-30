"""Typed domain events emitted by the SEO Pages module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.seo_meta import SeoMetadata


EVENT_CREATED = "seo_meta.created"
EVENT_UPDATED = "seo_meta.updated"
EVENT_DELETED = "seo_meta.deleted"
EVENT_STATUS_CHANGED = "seo_meta.status_changed"
EVENT_METRIC_ADVANCED = "seo_meta.metric_advanced"
EVENT_BULK_CREATED = "seo_meta.bulk_created"


def build_created_event(item: SeoMetadata) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="seo_meta",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: SeoMetadata, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="seo_meta",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="seo_meta",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: SeoMetadata, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="seo_meta",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: SeoMetadata, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="seo_meta",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.metric_value, "target": item.target_value},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="seo_meta",
        entity_id=None,
        payload={"count": count},
    )
