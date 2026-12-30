"""Domain unit tests for Quiz Bank."""
from __future__ import annotations

import pytest

from app.domain.models.quizzes import ALLOWED_STATUSES, QuizRecord


def test_quizzes_defaults() -> None:
    item = QuizRecord(name="Sample QuizRecord")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.score_pct == 0


def test_quizzes_progress_and_target() -> None:
    item = QuizRecord(**{'name': 'REST API Design Quiz', 'category': 'backend', 'status': 'passed', 'score_pct': 92, 'attempts': 2, 'pass_pct': 75, 'priority': 2, 'notes': 'Strong on status codes'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_quizzes_status_transition() -> None:
    item = QuizRecord(**{'name': 'REST API Design Quiz', 'category': 'backend', 'status': 'passed', 'score_pct': 92, 'attempts': 2, 'pass_pct': 75, 'priority': 2, 'notes': 'Strong on status codes'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_quizzes_advance_metric_and_clamp() -> None:
    item = QuizRecord(name="Metric Check", score_pct=5, pass_pct=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_quizzes_tags_and_serialization() -> None:
    item = QuizRecord(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
