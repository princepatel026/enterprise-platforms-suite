"""Typed domain events emitted by the Expense Tracker module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.expenses import Expense


EVENT_CREATED = "expenses.created"
EVENT_UPDATED = "expenses.updated"
EVENT_DELETED = "expenses.deleted"
EVENT_STATUS_CHANGED = "expenses.status_changed"
EVENT_METRIC_ADVANCED = "expenses.metric_advanced"
EVENT_BULK_CREATED = "expenses.bulk_created"


def build_created_event(item: Expense) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="expenses",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: Expense, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="expenses",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="expenses",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: Expense, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="expenses",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: Expense, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="expenses",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.amount_cents, "target": item.budget_cents},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="expenses",
        entity_id=None,
        payload={"count": count},
    )
