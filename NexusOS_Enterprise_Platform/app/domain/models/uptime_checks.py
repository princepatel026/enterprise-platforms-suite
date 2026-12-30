"""Domain entity and value rules for Uptime Monitor (uptime_checks)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('up', 'degraded', 'down', 'paused')
MODULE_KEY: str = "uptime_checks"
MODULE_TITLE: str = "Uptime Monitor"
MODULE_GROUP: str = "Platform"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class UptimeCheck:
    """Core domain aggregate for the Uptime Monitor module.

    Tracks primary identity, categorization, workflow status, primary metric
    (latency_ms), secondary metric (checks_passed), target threshold (sla_ms), and priority.
    """

    name: str
    category: str = "general"
    status: str = "up"
    latency_ms: int = 0
    checks_passed: int = 0
    sla_ms: int = 250
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of latency_ms relative to sla_ms."""
        if self.sla_ms <= 0:
            return 0.0
        return round(min(100.0, (self.latency_ms / self.sla_ms) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of latency_ms relative to sla_ms."""
        if self.sla_ms <= 0:
            return 0.0
        return round((self.latency_ms / self.sla_ms) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when latency_ms meets or exceeds sla_ms."""
        return self.latency_ms >= self.sla_ms

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit sla_ms."""
        return max(0, self.sla_ms - self.latency_ms)

    def parsed_tags(self) -> list[str]:
        """Parse comma-separated tags into normalized lowercase tokens."""
        return [t.strip().lower() for t in self.tags.split(",") if t.strip()]

    def has_tag(self, tag: str) -> bool:
        """Check whether the given tag is attached to this entity."""
        return tag.strip().lower() in self.parsed_tags()

    def touch(self) -> None:
        """Update modification timestamp to current UTC time."""
        self.updated_at = _utc_now()

    def transition_status(self, new_status: str) -> None:
        """Transition entity status if valid."""
        normalized = new_status.strip().lower()
        if normalized not in ALLOWED_STATUSES:
            raise ValueError(
                f"Invalid status '{new_status}' for UptimeCheck. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment latency_ms by delta and clamp at zero."""
        updated = self.latency_ms + delta
        if updated < 0:
            raise ValueError("latency_ms cannot become negative.")
        self.latency_ms = updated
        self.touch()
        return self.latency_ms

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "latency_ms": self.latency_ms,
            "checks_passed": self.checks_passed,
            "sla_ms": self.sla_ms,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
