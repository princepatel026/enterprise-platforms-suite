"""Domain unit tests for Plant Care Schedule."""
from __future__ import annotations

import pytest

from app.domain.models.plants import ALLOWED_STATUSES, PlantCare


def test_plants_defaults() -> None:
    item = PlantCare(name="Sample PlantCare")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.days_since_water == 0


def test_plants_progress_and_target() -> None:
    item = PlantCare(**{'name': 'Monstera Deliciosa', 'category': 'indoor', 'status': 'healthy', 'days_since_water': 4, 'health_score': 9, 'interval_days': 7, 'priority': 2, 'notes': 'Bright indirect light'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_plants_status_transition() -> None:
    item = PlantCare(**{'name': 'Monstera Deliciosa', 'category': 'indoor', 'status': 'healthy', 'days_since_water': 4, 'health_score': 9, 'interval_days': 7, 'priority': 2, 'notes': 'Bright indirect light'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_plants_advance_metric_and_clamp() -> None:
    item = PlantCare(name="Metric Check", days_since_water=5, interval_days=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_plants_tags_and_serialization() -> None:
    item = PlantCare(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
