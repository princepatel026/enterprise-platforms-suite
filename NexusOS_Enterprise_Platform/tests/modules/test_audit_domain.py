"""Domain unit tests for Audit Trail."""
from __future__ import annotations

import pytest

from app.domain.models.audit import ALLOWED_STATUSES, AuditEntry


def test_audit_defaults() -> None:
    item = AuditEntry(name="Sample AuditEntry")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.latency_ms == 0


def test_audit_progress_and_target() -> None:
    item = AuditEntry(**{'name': 'habit.created', 'category': 'mutation', 'status': 'verified', 'latency_ms': 14, 'actor_id': 1, 'sla_ms': 200, 'priority': 2, 'notes': 'Created Morning Run'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_audit_status_transition() -> None:
    item = AuditEntry(**{'name': 'habit.created', 'category': 'mutation', 'status': 'verified', 'latency_ms': 14, 'actor_id': 1, 'sla_ms': 200, 'priority': 2, 'notes': 'Created Morning Run'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_audit_advance_metric_and_clamp() -> None:
    item = AuditEntry(name="Metric Check", latency_ms=5, sla_ms=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_audit_tags_and_serialization() -> None:
    item = AuditEntry(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
