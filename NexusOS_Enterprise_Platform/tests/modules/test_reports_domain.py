"""Domain unit tests for Reports Engine."""
from __future__ import annotations

import pytest

from app.domain.models.reports import ALLOWED_STATUSES, ReportSpec


def test_reports_defaults() -> None:
    item = ReportSpec(name="Sample ReportSpec")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.rows_generated == 0


def test_reports_progress_and_target() -> None:
    item = ReportSpec(**{'name': 'Weekly Productivity Summary', 'category': 'executive', 'status': 'generated', 'rows_generated': 340, 'run_count': 12, 'schedule_days': 7, 'priority': 1, 'notes': 'Cross-module KPI'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_reports_status_transition() -> None:
    item = ReportSpec(**{'name': 'Weekly Productivity Summary', 'category': 'executive', 'status': 'generated', 'rows_generated': 340, 'run_count': 12, 'schedule_days': 7, 'priority': 1, 'notes': 'Cross-module KPI'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_reports_advance_metric_and_clamp() -> None:
    item = ReportSpec(name="Metric Check", rows_generated=5, schedule_days=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_reports_tags_and_serialization() -> None:
    item = ReportSpec(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
