"""Typed domain events emitted by the Deployment Tracker module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.deployments import DeploymentLog


EVENT_CREATED = "deployments.created"
EVENT_UPDATED = "deployments.updated"
EVENT_DELETED = "deployments.deleted"
EVENT_STATUS_CHANGED = "deployments.status_changed"
EVENT_METRIC_ADVANCED = "deployments.metric_advanced"
EVENT_BULK_CREATED = "deployments.bulk_created"


def build_created_event(item: DeploymentLog) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="deployments",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: DeploymentLog, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="deployments",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="deployments",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: DeploymentLog, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="deployments",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: DeploymentLog, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="deployments",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.duration_seconds, "target": item.target_seconds},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="deployments",
        entity_id=None,
        payload={"count": count},
    )
