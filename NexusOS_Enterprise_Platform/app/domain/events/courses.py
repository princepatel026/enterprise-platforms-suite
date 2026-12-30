"""Typed domain events emitted by the Course Progress Tracker module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.courses import CourseRecord


EVENT_CREATED = "courses.created"
EVENT_UPDATED = "courses.updated"
EVENT_DELETED = "courses.deleted"
EVENT_STATUS_CHANGED = "courses.status_changed"
EVENT_METRIC_ADVANCED = "courses.metric_advanced"
EVENT_BULK_CREATED = "courses.bulk_created"


def build_created_event(item: CourseRecord) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="courses",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: CourseRecord, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="courses",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="courses",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: CourseRecord, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="courses",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: CourseRecord, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="courses",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.lessons_done, "target": item.lessons_total},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="courses",
        entity_id=None,
        payload={"count": count},
    )
