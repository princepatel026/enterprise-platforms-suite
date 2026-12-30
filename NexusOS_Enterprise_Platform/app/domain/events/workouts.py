"""Typed domain events emitted by the Workout Logger module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.workouts import WorkoutLog


EVENT_CREATED = "workouts.created"
EVENT_UPDATED = "workouts.updated"
EVENT_DELETED = "workouts.deleted"
EVENT_STATUS_CHANGED = "workouts.status_changed"
EVENT_METRIC_ADVANCED = "workouts.metric_advanced"
EVENT_BULK_CREATED = "workouts.bulk_created"


def build_created_event(item: WorkoutLog) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="workouts",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: WorkoutLog, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="workouts",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="workouts",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: WorkoutLog, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="workouts",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: WorkoutLog, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="workouts",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.volume_kg, "target": item.target_volume_kg},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="workouts",
        entity_id=None,
        payload={"count": count},
    )
