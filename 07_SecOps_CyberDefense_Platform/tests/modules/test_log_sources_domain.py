"""Domain unit tests for Log Sources."""
from __future__ import annotations

import pytest

from app.domain.models.log_sources import ALLOWED_STATUSES, LogSource


def test_log_sources_defaults() -> None:
    item = LogSource(name="Sample LogSource")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_log_sources_progress_and_target() -> None:
    item = LogSource(**{'name': 'Log Sources Record Alpha', 'category': 'siem', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Log Sources.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_log_sources_status_transition() -> None:
    item = LogSource(**{'name': 'Log Sources Record Alpha', 'category': 'siem', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Log Sources.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_log_sources_advance_metric_and_clamp() -> None:
    item = LogSource(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_log_sources_tags_and_serialization() -> None:
    item = LogSource(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
