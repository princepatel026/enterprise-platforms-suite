"""Domain unit tests for Support Helpdesk."""
from __future__ import annotations

import pytest

from app.domain.models.tickets import ALLOWED_STATUSES, SupportTicket


def test_tickets_defaults() -> None:
    item = SupportTicket(name="Sample SupportTicket")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.response_minutes == 0


def test_tickets_progress_and_target() -> None:
    item = SupportTicket(**{'name': 'Export timeout on large DB', 'category': 'bug', 'status': 'triaged', 'response_minutes': 22, 'comments_count': 4, 'sla_minutes': 60, 'priority': 1, 'notes': 'Streaming fix queued'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_tickets_status_transition() -> None:
    item = SupportTicket(**{'name': 'Export timeout on large DB', 'category': 'bug', 'status': 'triaged', 'response_minutes': 22, 'comments_count': 4, 'sla_minutes': 60, 'priority': 1, 'notes': 'Streaming fix queued'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_tickets_advance_metric_and_clamp() -> None:
    item = SupportTicket(name="Metric Check", response_minutes=5, sla_minutes=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_tickets_tags_and_serialization() -> None:
    item = SupportTicket(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
