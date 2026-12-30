"""Domain entity and value rules for Workspace Settings (settings_store)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('enabled', 'disabled', 'beta', 'deprecated')
MODULE_KEY: str = "settings_store"
MODULE_TITLE: str = "Workspace Settings"
MODULE_GROUP: str = "Platform"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class WorkspaceSetting:
    """Core domain aggregate for the Workspace Settings module.

    Tracks primary identity, categorization, workflow status, primary metric
    (version_num), secondary metric (change_count), target threshold (rollout_pct), and priority.
    """

    name: str
    category: str = "general"
    status: str = "enabled"
    version_num: int = 0
    change_count: int = 0
    rollout_pct: int = 100
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of version_num relative to rollout_pct."""
        if self.rollout_pct <= 0:
            return 0.0
        return round(min(100.0, (self.version_num / self.rollout_pct) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of version_num relative to rollout_pct."""
        if self.rollout_pct <= 0:
            return 0.0
        return round((self.version_num / self.rollout_pct) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when version_num meets or exceeds rollout_pct."""
        return self.version_num >= self.rollout_pct

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit rollout_pct."""
        return max(0, self.rollout_pct - self.version_num)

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
                f"Invalid status '{new_status}' for WorkspaceSetting. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment version_num by delta and clamp at zero."""
        updated = self.version_num + delta
        if updated < 0:
            raise ValueError("version_num cannot become negative.")
        self.version_num = updated
        self.touch()
        return self.version_num

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "version_num": self.version_num,
            "change_count": self.change_count,
            "rollout_pct": self.rollout_pct,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
