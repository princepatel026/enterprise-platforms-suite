"""Typed domain events emitted by the Budget Planner module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.budgets import BudgetPlan


EVENT_CREATED = "budgets.created"
EVENT_UPDATED = "budgets.updated"
EVENT_DELETED = "budgets.deleted"
EVENT_STATUS_CHANGED = "budgets.status_changed"
EVENT_METRIC_ADVANCED = "budgets.metric_advanced"
EVENT_BULK_CREATED = "budgets.bulk_created"


def build_created_event(item: BudgetPlan) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="budgets",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: BudgetPlan, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="budgets",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="budgets",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: BudgetPlan, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="budgets",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: BudgetPlan, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="budgets",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.spent_cents, "target": item.limit_cents},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="budgets",
        entity_id=None,
        payload={"count": count},
    )
