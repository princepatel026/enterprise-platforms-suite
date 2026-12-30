"""Domain unit tests for Postmortems."""
from __future__ import annotations

import pytest

from app.domain.models.postmortems import ALLOWED_STATUSES, PostmortemDoc


def test_postmortems_defaults() -> None:
    item = PostmortemDoc(name="Sample PostmortemDoc")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_postmortems_progress_and_target() -> None:
    item = PostmortemDoc(**{'name': 'Postmortems Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Postmortems.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_postmortems_status_transition() -> None:
    item = PostmortemDoc(**{'name': 'Postmortems Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Postmortems.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_postmortems_advance_metric_and_clamp() -> None:
    item = PostmortemDoc(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_postmortems_tags_and_serialization() -> None:
    item = PostmortemDoc(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
