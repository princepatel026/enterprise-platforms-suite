"""Domain unit tests for Notification Center."""
from __future__ import annotations

import pytest

from app.domain.models.notifications import ALLOWED_STATUSES, Notification


def test_notifications_defaults() -> None:
    item = Notification(name="Sample Notification")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.severity == 0


def test_notifications_progress_and_target() -> None:
    item = Notification(**{'name': 'Daily Backup Completed', 'category': 'system', 'status': 'unread', 'severity': 1, 'retry_count': 0, 'ttl_hours': 24, 'priority': 3, 'notes': 'SQLite snapshot ok'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_notifications_status_transition() -> None:
    item = Notification(**{'name': 'Daily Backup Completed', 'category': 'system', 'status': 'unread', 'severity': 1, 'retry_count': 0, 'ttl_hours': 24, 'priority': 3, 'notes': 'SQLite snapshot ok'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_notifications_advance_metric_and_clamp() -> None:
    item = Notification(name="Metric Check", severity=5, ttl_hours=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_notifications_tags_and_serialization() -> None:
    item = Notification(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
