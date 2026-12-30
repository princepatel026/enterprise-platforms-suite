"""Domain unit tests for Bookmark Vault."""
from __future__ import annotations

import pytest

from app.domain.models.bookmarks import ALLOWED_STATUSES, Bookmark


def test_bookmarks_defaults() -> None:
    item = Bookmark(name="Sample Bookmark")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.click_count == 0


def test_bookmarks_progress_and_target() -> None:
    item = Bookmark(**{'name': 'FastAPI Documentation', 'category': 'engineering', 'status': 'favorite', 'click_count': 42, 'quality_rating': 5, 'review_days': 30, 'priority': 1, 'notes': 'https://fastapi.tiangolo.com'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_bookmarks_status_transition() -> None:
    item = Bookmark(**{'name': 'FastAPI Documentation', 'category': 'engineering', 'status': 'favorite', 'click_count': 42, 'quality_rating': 5, 'review_days': 30, 'priority': 1, 'notes': 'https://fastapi.tiangolo.com'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_bookmarks_advance_metric_and_clamp() -> None:
    item = Bookmark(name="Metric Check", click_count=5, review_days=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_bookmarks_tags_and_serialization() -> None:
    item = Bookmark(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
