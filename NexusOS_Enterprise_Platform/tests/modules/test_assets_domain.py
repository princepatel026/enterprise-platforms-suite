"""Domain unit tests for Asset Registry."""
from __future__ import annotations

import pytest

from app.domain.models.assets import ALLOWED_STATUSES, DigitalAsset


def test_assets_defaults() -> None:
    item = DigitalAsset(name="Sample DigitalAsset")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.size_kb == 0


def test_assets_progress_and_target() -> None:
    item = DigitalAsset(**{'name': 'Brand Kit 2026.zip', 'category': 'design', 'status': 'active', 'size_kb': 4200, 'downloads': 19, 'max_size_kb': 10240, 'priority': 2, 'notes': 'Logos and palette'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_assets_status_transition() -> None:
    item = DigitalAsset(**{'name': 'Brand Kit 2026.zip', 'category': 'design', 'status': 'active', 'size_kb': 4200, 'downloads': 19, 'max_size_kb': 10240, 'priority': 2, 'notes': 'Logos and palette'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_assets_advance_metric_and_clamp() -> None:
    item = DigitalAsset(name="Metric Check", size_kb=5, max_size_kb=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_assets_tags_and_serialization() -> None:
    item = DigitalAsset(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
