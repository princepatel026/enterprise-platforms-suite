"""Core platform tests for config, security, stats math, and event bus."""
from __future__ import annotations

import pytest

from app.core.config import settings
from app.core.events import DomainEvent, EventBus
from app.core.pagination import PageMeta, PageRequest
from app.core.security import generate_token, mask_secret, sanitize_text, sha256_digest, verify_digest
from app.core.stats_math import (
    attainment_ratio,
    detect_outliers_zscore,
    percentile,
    safe_mean,
    safe_median,
    safe_stdev,
)


def test_config_and_security() -> None:
    assert settings.version == "1.0.0"
    tok = generate_token(16)
    assert len(tok) >= 16
    digest = sha256_digest("nexus")
    assert verify_digest("nexus", digest) is True
    assert verify_digest("other", digest) is False
    assert sanitize_text("<script>hi</script>") == "scripthi/script"
    assert mask_secret("1234567890", 4) == "******7890"


def test_event_bus_and_pagination() -> None:
    seen: list[str] = []
    bus = EventBus()
    bus.subscribe("x.created", lambda e: seen.append(e.event_name))
    bus.publish(DomainEvent(event_name="x.created", module="x", entity_id=1))
    assert seen == ["x.created"]
    assert len(bus.recent(5)) == 1
    req = PageRequest(page=2, page_size=25)
    assert req.offset == 25
    meta = PageMeta(page=2, page_size=25, total_items=60)
    assert meta.total_pages == 3
    assert meta.has_next is True
    assert meta.has_prev is True
    with pytest.raises(ValueError):
        PageRequest(page=0, page_size=10)


def test_stats_math() -> None:
    vals = [10.0, 12.0, 11.0, 13.0, 100.0]
    assert safe_mean([]) == 0.0
    assert safe_median([1.0, 3.0, 2.0]) == 2.0
    assert safe_stdev([10.0]) == 0.0
    assert percentile(vals, 50.0) == 12.0
    assert attainment_ratio(50, 100) == 50.0
    assert isinstance(detect_outliers_zscore(vals, threshold=1.5), list)
