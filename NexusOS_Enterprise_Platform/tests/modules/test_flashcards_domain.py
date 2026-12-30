"""Domain unit tests for Flashcard Decks."""
from __future__ import annotations

import pytest

from app.domain.models.flashcards import ALLOWED_STATUSES, FlashcardDeck


def test_flashcards_defaults() -> None:
    item = FlashcardDeck(name="Sample FlashcardDeck")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.cards_mastered == 0


def test_flashcards_progress_and_target() -> None:
    item = FlashcardDeck(**{'name': 'Python Internals Deck', 'category': 'python', 'status': 'studying', 'cards_mastered': 34, 'reviews_done': 120, 'cards_total': 50, 'priority': 2, 'notes': 'GIL, asyncio, typing'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_flashcards_status_transition() -> None:
    item = FlashcardDeck(**{'name': 'Python Internals Deck', 'category': 'python', 'status': 'studying', 'cards_mastered': 34, 'reviews_done': 120, 'cards_total': 50, 'priority': 2, 'notes': 'GIL, asyncio, typing'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_flashcards_advance_metric_and_clamp() -> None:
    item = FlashcardDeck(name="Metric Check", cards_mastered=5, cards_total=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_flashcards_tags_and_serialization() -> None:
    item = FlashcardDeck(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
