"""Domain entity and value rules for Quiz Bank (quizzes)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


ALLOWED_STATUSES: tuple[str, ...] = ('draft', 'attempted', 'passed', 'failed')
MODULE_KEY: str = "quizzes"
MODULE_TITLE: str = "Quiz Bank"
MODULE_GROUP: str = "Learning"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class QuizRecord:
    """Core domain aggregate for the Quiz Bank module.

    Tracks primary identity, categorization, workflow status, primary metric
    (score_pct), secondary metric (attempts), target threshold (pass_pct), and priority.
    """

    name: str
    category: str = "general"
    status: str = "draft"
    score_pct: int = 0
    attempts: int = 0
    pass_pct: int = 75
    priority: int = 3
    notes: str = ""
    tags: str = ""
    id: int | None = None
    created_at: str = field(default_factory=_utc_now)
    updated_at: str = field(default_factory=_utc_now)

    def progress_percent(self) -> float:
        """Compute completion ratio of score_pct relative to pass_pct."""
        if self.pass_pct <= 0:
            return 0.0
        return round(min(100.0, (self.score_pct / self.pass_pct) * 100.0), 2)

    def raw_ratio_percent(self) -> float:
        """Compute uncapped ratio of score_pct relative to pass_pct."""
        if self.pass_pct <= 0:
            return 0.0
        return round((self.score_pct / self.pass_pct) * 100.0, 2)

    def is_target_met(self) -> bool:
        """Return True when score_pct meets or exceeds pass_pct."""
        return self.score_pct >= self.pass_pct

    def is_high_priority(self) -> bool:
        """Return True when priority is 1 (urgent) or 2 (high)."""
        return self.priority <= 2

    def remaining_to_target(self) -> int:
        """Return remaining units required to hit pass_pct."""
        return max(0, self.pass_pct - self.score_pct)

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
                f"Invalid status '{new_status}' for QuizRecord. Allowed: {ALLOWED_STATUSES}"
            )
        self.status = normalized
        self.touch()

    def advance_metric(self, delta: int = 1) -> int:
        """Increment score_pct by delta and clamp at zero."""
        updated = self.score_pct + delta
        if updated < 0:
            raise ValueError("score_pct cannot become negative.")
        self.score_pct = updated
        self.touch()
        return self.score_pct

    def to_dict(self) -> dict:
        """Serialize aggregate into a plain dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "score_pct": self.score_pct,
            "attempts": self.attempts,
            "pass_pct": self.pass_pct,
            "priority": self.priority,
            "notes": self.notes,
            "tags": self.tags,
            "progress_percent": self.progress_percent(),
            "is_target_met": self.is_target_met(),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
