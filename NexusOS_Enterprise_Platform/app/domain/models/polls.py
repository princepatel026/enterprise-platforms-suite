"""Domain entity and value rules for Poll & Voting Tracker (polls)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('draft', 'open', 'closed', 'archived')
MODULE_KEY: str = "polls"
MODULE_TITLE: str = "Poll & Voting Tracker"
MODULE_GROUP: str = "Operations"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class PollRecord:
    """Core domain aggregate for the Poll & Voting Tracker module.

    Tracks primary identity, categorization, workflow status, primary metric
    (votes_cast), secondary metric (options_count), target threshold (target_votes), and priority.
    """

    name: str
    category: str = "general"
    status: str = "draft"
    votes_cast: int = 0
    options_count: int = 0
    target_votes: int = 25
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of votes_cast relative to target_votes."""
        if self.target_votes <= 0:
            return 0.0
        return round(min(100.0, (self.votes_cast / self.target_votes) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of votes_cast relative to target_votes."""
        if self.target_votes <= 0:
            return 0.0
        return round((self.votes_cast / self.target_votes) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when votes_cast meets or exceeds target_votes."""
        return self.votes_cast >= self.target_votes

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit target_votes."""
        return max(0, self.target_votes - self.votes_cast)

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
                f"Invalid status '{new_status}' for PollRecord. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment votes_cast by delta and clamp at zero."""
        updated = self.votes_cast + delta
        if updated < 0:
            raise ValueError("votes_cast cannot become negative.")
        self.votes_cast = updated
        self.touch()
        return self.votes_cast

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "votes_cast": self.votes_cast,
            "options_count": self.options_count,
            "target_votes": self.target_votes,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
