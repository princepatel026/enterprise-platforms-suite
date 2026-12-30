"""Domain unit tests for Workspace Settings."""
from __future__ import annotations

import pytest

from app.domain.models.settings_store import ALLOWED_STATUSES, WorkspaceSetting


def test_settings_store_defaults() -> None:
    item = WorkspaceSetting(name="Sample WorkspaceSetting")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.version_num == 0


def test_settings_store_progress_and_target() -> None:
    item = WorkspaceSetting(**{'name': 'feature.dark_mode', 'category': 'ui', 'status': 'enabled', 'version_num': 2, 'change_count': 3, 'rollout_pct': 100, 'priority': 2, 'notes': 'Default enabled'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_settings_store_status_transition() -> None:
    item = WorkspaceSetting(**{'name': 'feature.dark_mode', 'category': 'ui', 'status': 'enabled', 'version_num': 2, 'change_count': 3, 'rollout_pct': 100, 'priority': 2, 'notes': 'Default enabled'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_settings_store_advance_metric_and_clamp() -> None:
    item = WorkspaceSetting(name="Metric Check", version_num=5, rollout_pct=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_settings_store_tags_and_serialization() -> None:
    item = WorkspaceSetting(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
