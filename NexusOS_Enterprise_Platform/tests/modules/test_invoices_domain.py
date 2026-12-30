"""Domain unit tests for Invoice Management."""
from __future__ import annotations

import pytest

from app.domain.models.invoices import ALLOWED_STATUSES, Invoice


def test_invoices_defaults() -> None:
    item = Invoice(name="Sample Invoice")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.amount_cents == 0


def test_invoices_progress_and_target() -> None:
    item = Invoice(**{'name': 'INV-2026-001 Acme Corp', 'category': 'consulting', 'status': 'sent', 'amount_cents': 150000, 'line_items': 4, 'due_days': 30, 'priority': 1, 'notes': 'Net-30 terms'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_invoices_status_transition() -> None:
    item = Invoice(**{'name': 'INV-2026-001 Acme Corp', 'category': 'consulting', 'status': 'sent', 'amount_cents': 150000, 'line_items': 4, 'due_days': 30, 'priority': 1, 'notes': 'Net-30 terms'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_invoices_advance_metric_and_clamp() -> None:
    item = Invoice(name="Metric Check", amount_cents=5, due_days=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_invoices_tags_and_serialization() -> None:
    item = Invoice(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
