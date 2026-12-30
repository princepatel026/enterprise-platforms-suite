"""Domain unit tests for Deployment Tracker."""
from __future__ import annotations

import pytest

from app.domain.models.deployments import ALLOWED_STATUSES, DeploymentLog


def test_deployments_defaults() -> None:
    item = DeploymentLog(name="Sample DeploymentLog")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.duration_seconds == 0


def test_deployments_progress_and_target() -> None:
    item = DeploymentLog(**{'name': 'Release v1.0.0 Prod', 'category': 'production', 'status': 'succeeded', 'duration_seconds': 84, 'services_updated': 3, 'target_seconds': 120, 'priority': 1, 'notes': 'Zero-downtime rollout'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_deployments_status_transition() -> None:
    item = DeploymentLog(**{'name': 'Release v1.0.0 Prod', 'category': 'production', 'status': 'succeeded', 'duration_seconds': 84, 'services_updated': 3, 'target_seconds': 120, 'priority': 1, 'notes': 'Zero-downtime rollout'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_deployments_advance_metric_and_clamp() -> None:
    item = DeploymentLog(name="Metric Check", duration_seconds=5, target_seconds=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_deployments_tags_and_serialization() -> None:
    item = DeploymentLog(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
