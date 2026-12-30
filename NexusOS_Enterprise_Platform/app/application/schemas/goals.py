"""Pydantic v2 request and response schemas for Goal & Milestone Planner."""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class GoalCreate(BaseModel):
    """Input payload for creating a new Goal."""

    name: str = Field(..., min_length=1, max_length=200)
    category: str = Field("general", min_length=1, max_length=60)
    status: str = Field("planned", min_length=1, max_length=40)
    milestones_done: int = Field(0, ge=0, le=100_000_000)
    confidence_score: int = Field(0, ge=0, le=100_000_000)
    milestones_total: int = Field(5, ge=1, le=100_000_000)
    priority: int = Field(3, ge=1, le=5)
    notes: str = Field("", max_length=2000)
    tags: str = Field("", max_length=500)


class GoalUpdate(BaseModel):
    """Partial update payload for modifying an existing Goal."""

    name: str | None = Field(None, min_length=1, max_length=200)
    category: str | None = Field(None, min_length=1, max_length=60)
    status: str | None = Field(None, min_length=1, max_length=40)
    milestones_done: int | None = Field(None, ge=0, le=100_000_000)
    confidence_score: int | None = Field(None, ge=0, le=100_000_000)
    milestones_total: int | None = Field(None, ge=1, le=100_000_000)
    priority: int | None = Field(None, ge=1, le=5)
    notes: str | None = Field(None, max_length=2000)
    tags: str | None = Field(None, max_length=500)


class GoalBulkCreate(BaseModel):
    """Payload for inserting up to 100 records in one batch."""

    items: list[GoalCreate] = Field(..., min_length=1, max_length=100)


class GoalBulkDelete(BaseModel):
    """Payload for deleting multiple records by id."""

    ids: list[int] = Field(..., min_length=1, max_length=200)


class GoalStatusChange(BaseModel):
    """Payload for explicit status workflow transition."""

    status: str = Field(..., min_length=1, max_length=40)


class GoalMetricAdvance(BaseModel):
    """Payload for incrementing or decrementing milestones_done."""

    delta: int = Field(1, ge=-100_000, le=100_000)


class GoalResponse(BaseModel):
    """Output DTO representing a persisted Goal."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    status: str
    milestones_done: int
    confidence_score: int
    milestones_total: int
    priority: int
    notes: str
    tags: str
    progress_percent: float
    is_target_met: bool
    created_at: str
    updated_at: str


class GoalPageResponse(BaseModel):
    """Paginated listing envelope for Goal queries."""

    items: list[GoalResponse]
    total_items: int
    page: int
    page_size: int
    total_pages: int
    has_next: bool
    has_prev: bool


class GoalSummaryResponse(BaseModel):
    """Aggregated analytics summary for Goal & Milestone Planner."""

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
