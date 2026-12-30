"""Pydantic v2 request and response schemas for Hydration Tracker."""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class HydrationLogCreate(BaseModel):
    """Input payload for creating a new HydrationLog."""

    name: str = Field(..., min_length=1, max_length=200)
    category: str = Field("general", min_length=1, max_length=60)
    status: str = Field("logged", min_length=1, max_length=40)
    amount_ml: int = Field(0, ge=0, le=100_000_000)
    electrolyte_score: int = Field(0, ge=0, le=100_000_000)
    daily_goal_ml: int = Field(2500, ge=1, le=100_000_000)
    priority: int = Field(3, ge=1, le=5)
    notes: str = Field("", max_length=2000)
    tags: str = Field("", max_length=500)


class HydrationLogUpdate(BaseModel):
    """Partial update payload for modifying an existing HydrationLog."""

    name: str | None = Field(None, min_length=1, max_length=200)
    category: str | None = Field(None, min_length=1, max_length=60)
    status: str | None = Field(None, min_length=1, max_length=40)
    amount_ml: int | None = Field(None, ge=0, le=100_000_000)
    electrolyte_score: int | None = Field(None, ge=0, le=100_000_000)
    daily_goal_ml: int | None = Field(None, ge=1, le=100_000_000)
    priority: int | None = Field(None, ge=1, le=5)
    notes: str | None = Field(None, max_length=2000)
    tags: str | None = Field(None, max_length=500)


class HydrationLogBulkCreate(BaseModel):
    """Payload for inserting up to 100 records in one batch."""

    items: list[HydrationLogCreate] = Field(..., min_length=1, max_length=100)


class HydrationLogBulkDelete(BaseModel):
    """Payload for deleting multiple records by id."""

    ids: list[int] = Field(..., min_length=1, max_length=200)


class HydrationLogStatusChange(BaseModel):
    """Payload for explicit status workflow transition."""

    status: str = Field(..., min_length=1, max_length=40)


class HydrationLogMetricAdvance(BaseModel):
    """Payload for incrementing or decrementing amount_ml."""

    delta: int = Field(1, ge=-100_000, le=100_000)


class HydrationLogResponse(BaseModel):
    """Output DTO representing a persisted HydrationLog."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    status: str
    amount_ml: int
    electrolyte_score: int
    daily_goal_ml: int
    priority: int
    notes: str
    tags: str
    progress_percent: float
    is_target_met: bool
    created_at: str
    updated_at: str


class HydrationLogPageResponse(BaseModel):
    """Paginated listing envelope for HydrationLog queries."""

    items: list[HydrationLogResponse]
    total_items: int
    page: int
    page_size: int
    total_pages: int
    has_next: bool
    has_prev: bool


class HydrationLogSummaryResponse(BaseModel):
    """Aggregated analytics summary for Hydration Tracker."""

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
