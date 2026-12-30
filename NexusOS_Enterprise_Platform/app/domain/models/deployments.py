"""Domain entity and value rules for Deployment Tracker (deployments)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('queued', 'rolling_out', 'succeeded', 'rolled_back')
MODULE_KEY: str = "deployments"
MODULE_TITLE: str = "Deployment Tracker"
MODULE_GROUP: str = "Platform"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class DeploymentLog:
    """Core domain aggregate for the Deployment Tracker module.

    Tracks primary identity, categorization, workflow status, primary metric
    (duration_seconds), secondary metric (services_updated), target threshold (target_seconds), and priority.
    """

    name: str
    category: str = "general"
    status: str = "queued"
    duration_seconds: int = 0
    services_updated: int = 0
    target_seconds: int = 120
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of duration_seconds relative to target_seconds."""
        if self.target_seconds <= 0:
            return 0.0
        return round(min(100.0, (self.duration_seconds / self.target_seconds) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of duration_seconds relative to target_seconds."""
        if self.target_seconds <= 0:
            return 0.0
        return round((self.duration_seconds / self.target_seconds) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when duration_seconds meets or exceeds target_seconds."""
        return self.duration_seconds >= self.target_seconds

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit target_seconds."""
        return max(0, self.target_seconds - self.duration_seconds)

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
                f"Invalid status '{new_status}' for DeploymentLog. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment duration_seconds by delta and clamp at zero."""
        updated = self.duration_seconds + delta
        if updated < 0:
            raise ValueError("duration_seconds cannot become negative.")
        self.duration_seconds = updated
        self.touch()
        return self.duration_seconds

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "duration_seconds": self.duration_seconds,
            "services_updated": self.services_updated,
            "target_seconds": self.target_seconds,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
