"""Typed domain events emitted by the Quiz Bank module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.quizzes import QuizRecord


EVENT_CREATED = "quizzes.created"
EVENT_UPDATED = "quizzes.updated"
EVENT_DELETED = "quizzes.deleted"
EVENT_STATUS_CHANGED = "quizzes.status_changed"
EVENT_METRIC_ADVANCED = "quizzes.metric_advanced"
EVENT_BULK_CREATED = "quizzes.bulk_created"


def build_created_event(item: QuizRecord) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="quizzes",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: QuizRecord, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="quizzes",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="quizzes",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: QuizRecord, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="quizzes",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: QuizRecord, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="quizzes",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.score_pct, "target": item.pass_pct},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="quizzes",
        entity_id=None,
        payload={"count": count},
    )
