"""Domain unit tests for Backups."""
from __future__ import annotations

import pytest

from app.domain.models.backups import ALLOWED_STATUSES, BackupJob


def test_backups_defaults() -> None:
    item = BackupJob(name="Sample BackupJob")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_backups_progress_and_target() -> None:
    item = BackupJob(**{'name': 'Backups Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Backups.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_backups_status_transition() -> None:
    item = BackupJob(**{'name': 'Backups Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Backups.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_backups_advance_metric_and_clamp() -> None:
    item = BackupJob(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_backups_tags_and_serialization() -> None:
    item = BackupJob(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
