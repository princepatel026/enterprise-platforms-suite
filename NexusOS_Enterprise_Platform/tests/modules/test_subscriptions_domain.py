"""Domain unit tests for Subscription Tracker."""
from __future__ import annotations

import pytest

from app.domain.models.subscriptions import ALLOWED_STATUSES, Subscription


def test_subscriptions_defaults() -> None:
    item = Subscription(name="Sample Subscription")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.monthly_cents == 0


def test_subscriptions_progress_and_target() -> None:
    item = Subscription(**{'name': 'GitHub Pro', 'category': 'developer', 'status': 'active', 'monthly_cents': 400, 'seats': 1, 'renewal_day': 12, 'priority': 2, 'notes': 'Annual billed'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_subscriptions_status_transition() -> None:
    item = Subscription(**{'name': 'GitHub Pro', 'category': 'developer', 'status': 'active', 'monthly_cents': 400, 'seats': 1, 'renewal_day': 12, 'priority': 2, 'notes': 'Annual billed'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_subscriptions_advance_metric_and_clamp() -> None:
    item = Subscription(name="Metric Check", monthly_cents=5, renewal_day=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_subscriptions_tags_and_serialization() -> None:
    item = Subscription(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
