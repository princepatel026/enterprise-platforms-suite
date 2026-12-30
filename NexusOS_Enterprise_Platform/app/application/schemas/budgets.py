"""Pydantic v2 request and response schemas for Budget Planner."""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class BudgetPlanCreate(BaseModel):
    """Input payload for creating a new BudgetPlan."""

    name: str = Field(..., min_length=1, max_length=200)
    category: str = Field("general", min_length=1, max_length=60)
    status: str = Field("active", min_length=1, max_length=40)
    spent_cents: int = Field(0, ge=0, le=100_000_000)
    rollover_cents: int = Field(0, ge=0, le=100_000_000)
    limit_cents: int = Field(50000, ge=1, le=100_000_000)
    priority: int = Field(3, ge=1, le=5)
    notes: str = Field("", max_length=2000)
    tags: str = Field("", max_length=500)


class BudgetPlanUpdate(BaseModel):
    """Partial update payload for modifying an existing BudgetPlan."""

    name: str | None = Field(None, min_length=1, max_length=200)
    category: str | None = Field(None, min_length=1, max_length=60)
    status: str | None = Field(None, min_length=1, max_length=40)
    spent_cents: int | None = Field(None, ge=0, le=100_000_000)
    rollover_cents: int | None = Field(None, ge=0, le=100_000_000)
    limit_cents: int | None = Field(None, ge=1, le=100_000_000)
    priority: int | None = Field(None, ge=1, le=5)
    notes: str | None = Field(None, max_length=2000)
    tags: str | None = Field(None, max_length=500)


class BudgetPlanBulkCreate(BaseModel):
    """Payload for inserting up to 100 records in one batch."""

    items: list[BudgetPlanCreate] = Field(..., min_length=1, max_length=100)


class BudgetPlanBulkDelete(BaseModel):
    """Payload for deleting multiple records by id."""

    ids: list[int] = Field(..., min_length=1, max_length=200)


class BudgetPlanStatusChange(BaseModel):
    """Payload for explicit status workflow transition."""

    status: str = Field(..., min_length=1, max_length=40)


class BudgetPlanMetricAdvance(BaseModel):
    """Payload for incrementing or decrementing spent_cents."""

    delta: int = Field(1, ge=-100_000, le=100_000)


class BudgetPlanResponse(BaseModel):
    """Output DTO representing a persisted BudgetPlan."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    status: str
    spent_cents: int
    rollover_cents: int
    limit_cents: int
    priority: int
    notes: str
    tags: str
    progress_percent: float
    is_target_met: bool
    created_at: str
    updated_at: str


class BudgetPlanPageResponse(BaseModel):
    """Paginated listing envelope for BudgetPlan queries."""

    items: list[BudgetPlanResponse]
    total_items: int
    page: int
    page_size: int
    total_pages: int
    has_next: bool
    has_prev: bool


class BudgetPlanSummaryResponse(BaseModel):
    """Aggregated analytics summary for Budget Planner."""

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
