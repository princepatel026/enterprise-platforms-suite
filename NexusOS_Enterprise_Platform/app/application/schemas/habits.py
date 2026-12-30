"""Pydantic v2 request and response schemas for Habit Tracker."""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class HabitCreate(BaseModel):
    """Input payload for creating a new Habit."""

    name: str = Field(..., min_length=1, max_length=200)
    category: str = Field("general", min_length=1, max_length=60)
    status: str = Field("active", min_length=1, max_length=40)
    streak: int = Field(0, ge=0, le=100_000_000)
    best_streak: int = Field(0, ge=0, le=100_000_000)
    target_per_week: int = Field(5, ge=1, le=100_000_000)
    priority: int = Field(3, ge=1, le=5)
    notes: str = Field("", max_length=2000)
    tags: str = Field("", max_length=500)


class HabitUpdate(BaseModel):
    """Partial update payload for modifying an existing Habit."""

    name: str | None = Field(None, min_length=1, max_length=200)
    category: str | None = Field(None, min_length=1, max_length=60)
    status: str | None = Field(None, min_length=1, max_length=40)
    streak: int | None = Field(None, ge=0, le=100_000_000)
    best_streak: int | None = Field(None, ge=0, le=100_000_000)
    target_per_week: int | None = Field(None, ge=1, le=100_000_000)
    priority: int | None = Field(None, ge=1, le=5)
    notes: str | None = Field(None, max_length=2000)
    tags: str | None = Field(None, max_length=500)


class HabitBulkCreate(BaseModel):
    """Payload for inserting up to 100 records in one batch."""

    items: list[HabitCreate] = Field(..., min_length=1, max_length=100)


class HabitBulkDelete(BaseModel):
    """Payload for deleting multiple records by id."""

    ids: list[int] = Field(..., min_length=1, max_length=200)


class HabitStatusChange(BaseModel):
    """Payload for explicit status workflow transition."""

    status: str = Field(..., min_length=1, max_length=40)


class HabitMetricAdvance(BaseModel):
    """Payload for incrementing or decrementing streak."""

    delta: int = Field(1, ge=-100_000, le=100_000)


class HabitResponse(BaseModel):
    """Output DTO representing a persisted Habit."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    status: str
    streak: int
    best_streak: int
    target_per_week: int
    priority: int
    notes: str
    tags: str
    progress_percent: float
    is_target_met: bool
    created_at: str
    updated_at: str


class HabitPageResponse(BaseModel):
    """Paginated listing envelope for Habit queries."""

    items: list[HabitResponse]
    total_items: int
    page: int
    page_size: int
    total_pages: int
    has_next: bool
    has_prev: bool


class HabitSummaryResponse(BaseModel):
    """Aggregated analytics summary for Habit Tracker."""

    module: str
    total_items: int
    target_met_count: int
    target_met_rate: float
    high_priority_count: int
    metric_total: int
    metric_mean: float
    metric_median: float
    metric_stdev: float
    metric_p95: float
    metric_min: int
    metric_max: int
    secondary_total: int
    status_breakdown: dict[str, int]
    category_breakdown: dict[str, int]
    priority_breakdown: dict[str, int]
    outlier_ids: list[int]
