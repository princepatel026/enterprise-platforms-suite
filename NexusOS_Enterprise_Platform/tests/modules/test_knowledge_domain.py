"""Domain unit tests for Knowledge Base."""
from __future__ import annotations

import pytest

from app.domain.models.knowledge import ALLOWED_STATUSES, Article


def test_knowledge_defaults() -> None:
    item = Article(name="Sample Article")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.view_count == 0


def test_knowledge_progress_and_target() -> None:
    item = Article(**{'name': 'Onboarding Runbook', 'category': 'ops', 'status': 'published', 'view_count': 154, 'helpful_votes': 28, 'target_views': 100, 'priority': 1, 'notes': 'Start-to-finish guide'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_knowledge_status_transition() -> None:
    item = Article(**{'name': 'Onboarding Runbook', 'category': 'ops', 'status': 'published', 'view_count': 154, 'helpful_votes': 28, 'target_views': 100, 'priority': 1, 'notes': 'Start-to-finish guide'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_knowledge_advance_metric_and_clamp() -> None:
    item = Article(name="Metric Check", view_count=5, target_views=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_knowledge_tags_and_serialization() -> None:
    item = Article(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
