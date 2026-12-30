"""Domain unit tests for CRM Contacts."""
from __future__ import annotations

import pytest

from app.domain.models.contacts import ALLOWED_STATUSES, Contact


def test_contacts_defaults() -> None:
    item = Contact(name="Sample Contact")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.interactions == 0


def test_contacts_progress_and_target() -> None:
    item = Contact(**{'name': 'Aarav Sharma', 'category': 'partner', 'status': 'vip', 'interactions': 12, 'score': 92, 'follow_up_days': 7, 'priority': 1, 'notes': 'aarav@example.com'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_contacts_status_transition() -> None:
    item = Contact(**{'name': 'Aarav Sharma', 'category': 'partner', 'status': 'vip', 'interactions': 12, 'score': 92, 'follow_up_days': 7, 'priority': 1, 'notes': 'aarav@example.com'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_contacts_advance_metric_and_clamp() -> None:
    item = Contact(name="Metric Check", interactions=5, follow_up_days=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_contacts_tags_and_serialization() -> None:
    item = Contact(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
