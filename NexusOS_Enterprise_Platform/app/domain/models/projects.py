"""Domain entity and value rules for Project Portfolio (projects)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('planning', 'active', 'at_risk', 'completed')
MODULE_KEY: str = "projects"
MODULE_TITLE: str = "Project Portfolio"
MODULE_GROUP: str = "Operations"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class ProjectRecord:
    """Core domain aggregate for the Project Portfolio module.

    Tracks primary identity, categorization, workflow status, primary metric
    (progress_pct), secondary metric (team_size), target threshold (target_pct), and priority.
    """

    name: str
    category: str = "general"
    status: str = "planning"
    progress_pct: int = 0
    team_size: int = 0
    target_pct: int = 100
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of progress_pct relative to target_pct."""
        if self.target_pct <= 0:
            return 0.0
        return round(min(100.0, (self.progress_pct / self.target_pct) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of progress_pct relative to target_pct."""
        if self.target_pct <= 0:
            return 0.0
        return round((self.progress_pct / self.target_pct) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when progress_pct meets or exceeds target_pct."""
        return self.progress_pct >= self.target_pct

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit target_pct."""
        return max(0, self.target_pct - self.progress_pct)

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
                f"Invalid status '{new_status}' for ProjectRecord. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment progress_pct by delta and clamp at zero."""
        updated = self.progress_pct + delta
        if updated < 0:
            raise ValueError("progress_pct cannot become negative.")
        self.progress_pct = updated
        self.touch()
        return self.progress_pct

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "progress_pct": self.progress_pct,
            "team_size": self.team_size,
            "target_pct": self.target_pct,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
