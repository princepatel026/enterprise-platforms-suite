"""Domain unit tests for SEO Pages."""
from __future__ import annotations

import pytest

from app.domain.models.seo_meta import ALLOWED_STATUSES, SeoMetadata


def test_seo_meta_defaults() -> None:
    item = SeoMetadata(name="Sample SeoMetadata")
    assert item.id is None
    assert item.status in ALLOWED_STATUSES
    assert item.priority == 3
    assert item.metric_value == 0


def test_seo_meta_progress_and_target() -> None:
    item = SeoMetadata(**{'name': 'SEO Pages Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for SEO Pages.'})
    assert 0.0 <= item.progress_percent() <= 100.0
    assert isinstance(item.is_target_met(), bool)
    assert item.remaining_to_target() >= 0


def test_seo_meta_status_transition() -> None:
    item = SeoMetadata(**{'name': 'SEO Pages Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for SEO Pages.'})
    target_status = ALLOWED_STATUSES[-1]
    item.transition_status(target_status)
    assert item.status == target_status
    with pytest.raises(ValueError):
        item.transition_status("invalid_status_xyz")


def test_seo_meta_advance_metric_and_clamp() -> None:
    item = SeoMetadata(name="Metric Check", metric_value=5, target_value=10)
    assert item.advance_metric(3) == 8
    assert item.advance_metric(-2) == 6
    with pytest.raises(ValueError):
        item.advance_metric(-100)


def test_seo_meta_tags_and_serialization() -> None:
    item = SeoMetadata(name="Tagged", tags="alpha, Beta , gamma")
    assert item.parsed_tags() == ["alpha", "beta", "gamma"]
    assert item.has_tag("BETA") is True
    assert item.has_tag("delta") is False
    data = item.to_dict()
    assert data["name"] == "Tagged"
    assert "progress_percent" in data
