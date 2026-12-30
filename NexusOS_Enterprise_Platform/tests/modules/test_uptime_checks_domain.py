"""Domain unit tests for Uptime Monitor."""
from __future__ import annotations

import pytest

from app.domain.models.uptime_checks import ALLOWED_STATUSES, UptimeCheck


def test_uptime_checks_defaults() -> None:
    item = UptimeCheck(name="Sample UptimeCheck")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.latency_ms == 0


def test_uptime_checks_progress_and_target() -> None:
    item = UptimeCheck(**{'name': 'Primary API Gateway', 'category': 'api', 'status': 'up', 'latency_ms': 42, 'checks_passed': 1440, 'sla_ms': 250, 'priority': 1, 'notes': 'https://api.example.com/health'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_uptime_checks_status_transition() -> None:
    item = UptimeCheck(**{'name': 'Primary API Gateway', 'category': 'api', 'status': 'up', 'latency_ms': 42, 'checks_passed': 1440, 'sla_ms': 250, 'priority': 1, 'notes': 'https://api.example.com/health'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_uptime_checks_advance_metric_and_clamp() -> None:
    item = UptimeCheck(name="Metric Check", latency_ms=5, sla_ms=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_uptime_checks_tags_and_serialization() -> None:
    item = UptimeCheck(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
