"""Domain unit tests for Webhook Manager."""
from __future__ import annotations

import pytest

from app.domain.models.webhooks import ALLOWED_STATUSES, WebhookSub


def test_webhooks_defaults() -> None:
    item = WebhookSub(name="Sample WebhookSub")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.deliveries == 0


def test_webhooks_progress_and_target() -> None:
    item = WebhookSub(**{'name': 'Slack Alerts Hook', 'category': 'alerts', 'status': 'active', 'deliveries': 120, 'failures': 1, 'max_retries': 5, 'priority': 1, 'notes': 'https://hooks.example.com/a'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_webhooks_status_transition() -> None:
    item = WebhookSub(**{'name': 'Slack Alerts Hook', 'category': 'alerts', 'status': 'active', 'deliveries': 120, 'failures': 1, 'max_retries': 5, 'priority': 1, 'notes': 'https://hooks.example.com/a'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_webhooks_advance_metric_and_clamp() -> None:
    item = WebhookSub(name="Metric Check", deliveries=5, max_retries=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_webhooks_tags_and_serialization() -> None:
    item = WebhookSub(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
