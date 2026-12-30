"""Domain unit tests for Code Snippet Vault."""
from __future__ import annotations

import pytest

from app.domain.models.snippets import ALLOWED_STATUSES, CodeSnippet


def test_snippets_defaults() -> None:
    item = CodeSnippet(name="Sample CodeSnippet")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.use_count == 0


def test_snippets_progress_and_target() -> None:
    item = CodeSnippet(**{'name': 'SQLite WAL Connection', 'category': 'python', 'status': 'favorite', 'use_count': 31, 'stars': 5, 'line_count': 12, 'priority': 1, 'notes': 'PRAGMA journal_mode=WAL;'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_snippets_status_transition() -> None:
    item = CodeSnippet(**{'name': 'SQLite WAL Connection', 'category': 'python', 'status': 'favorite', 'use_count': 31, 'stars': 5, 'line_count': 12, 'priority': 1, 'notes': 'PRAGMA journal_mode=WAL;'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_snippets_advance_metric_and_clamp() -> None:
    item = CodeSnippet(name="Metric Check", use_count=5, line_count=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_snippets_tags_and_serialization() -> None:
    item = CodeSnippet(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
