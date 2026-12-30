"""Typed domain events emitted by the Flashcard Decks module."""
from __future__ import annotations

from app.core.events import DomainEvent
from app.domain.models.flashcards import FlashcardDeck


EVENT_CREATED = "flashcards.created"
EVENT_UPDATED = "flashcards.updated"
EVENT_DELETED = "flashcards.deleted"
EVENT_STATUS_CHANGED = "flashcards.status_changed"
EVENT_METRIC_ADVANCED = "flashcards.metric_advanced"
EVENT_BULK_CREATED = "flashcards.bulk_created"


def build_created_event(item: FlashcardDeck) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_CREATED,
        module="flashcards",
        entity_id=item.id,
        payload={"name": item.name, "category": item.category, "status": item.status},
    )


def build_updated_event(item: FlashcardDeck, changed_fields: list[str]) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_UPDATED,
        module="flashcards",
        entity_id=item.id,
        payload={"name": item.name, "changed_fields": changed_fields},
    )


def build_deleted_event(item_id: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_DELETED,
        module="flashcards",
        entity_id=item_id,
        payload={"deleted_id": item_id},
    )


def build_status_changed_event(item: FlashcardDeck, old_status: str, new_status: str) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_STATUS_CHANGED,
        module="flashcards",
        entity_id=item.id,
        payload={"old_status": old_status, "new_status": new_status},
    )


def build_metric_advanced_event(item: FlashcardDeck, delta: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_METRIC_ADVANCED,
        module="flashcards",
        entity_id=item.id,
        payload={"delta": delta, "new_value": item.cards_mastered, "target": item.cards_total},
    )


def build_bulk_created_event(count: int) -> DomainEvent:
    return DomainEvent(
        event_name=EVENT_BULK_CREATED,
        module="flashcards",
        entity_id=None,
        payload={"count": count},
    )
