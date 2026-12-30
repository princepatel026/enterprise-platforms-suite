"""Typed domain events emitted by the Project Portfolio module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.projects import ProjectRecord


EVENT_CREATED = "projects.created"
EVENT_UPDATED = "projects.updated"
EVENT_DELETED = "projects.deleted"
EVENT_STATUS_CHANGED = "projects.status_changed"
EVENT_METRIC_ADVANCED = "projects.metric_advanced"
EVENT_BULK_CREATED = "projects.bulk_created"


def build_created_event(item: ProjectRecord) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="projects",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: ProjectRecord, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="projects",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="projects",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: ProjectRecord, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="projects",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: ProjectRecord, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="projects",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.progress_pct, "target": item.target_pct},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="projects",
        entity_id=None,
        payload={"count": count},
    )
