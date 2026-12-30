"""Domain entity and value rules for Asset Registry (assets)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('staging', 'active', 'locked', 'archived')
MODULE_KEY: str = "assets"
MODULE_TITLE: str = "Asset Registry"
MODULE_GROUP: str = "Platform"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class DigitalAsset:
    """Core domain aggregate for the Asset Registry module.

    Tracks primary identity, categorization, workflow status, primary metric
    (size_kb), secondary metric (downloads), target threshold (max_size_kb), and priority.
    """

    name: str
    category: str = "general"
    status: str = "staging"
    size_kb: int = 0
    downloads: int = 0
    max_size_kb: int = 10240
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of size_kb relative to max_size_kb."""
        if self.max_size_kb <= 0:
            return 0.0
        return round(min(100.0, (self.size_kb / self.max_size_kb) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of size_kb relative to max_size_kb."""
        if self.max_size_kb <= 0:
            return 0.0
        return round((self.size_kb / self.max_size_kb) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when size_kb meets or exceeds max_size_kb."""
        return self.size_kb >= self.max_size_kb

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit max_size_kb."""
        return max(0, self.max_size_kb - self.size_kb)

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
                f"Invalid status '{new_status}' for DigitalAsset. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment size_kb by delta and clamp at zero."""
        updated = self.size_kb + delta
        if updated < 0:
            raise ValueError("size_kb cannot become negative.")
        self.size_kb = updated
        self.touch()
        return self.size_kb

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "size_kb": self.size_kb,
            "downloads": self.downloads,
            "max_size_kb": self.max_size_kb,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
