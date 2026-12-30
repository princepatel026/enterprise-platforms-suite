"""Domain unit tests for Incident Response Log."""
from __future__ import annotations

import pytest

from app.domain.models.incidents import ALLOWED_STATUSES, IncidentRecord


def test_incidents_defaults() -> None:
    item = IncidentRecord(name="Sample IncidentRecord")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.mttr_minutes == 0


def test_incidents_progress_and_target() -> None:
    item = IncidentRecord(**{'name': 'High Read Latency Spike', 'category': 'database', 'status': 'resolved', 'mttr_minutes': 28, 'affected_users': 12, 'sla_minutes': 60, 'priority': 1, 'notes': 'Added missing index'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_incidents_status_transition() -> None:
    item = IncidentRecord(**{'name': 'High Read Latency Spike', 'category': 'database', 'status': 'resolved', 'mttr_minutes': 28, 'affected_users': 12, 'sla_minutes': 60, 'priority': 1, 'notes': 'Added missing index'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_incidents_advance_metric_and_clamp() -> None:
    item = IncidentRecord(name="Metric Check", mttr_minutes=5, sla_minutes=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_incidents_tags_and_serialization() -> None:
    item = IncidentRecord(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
