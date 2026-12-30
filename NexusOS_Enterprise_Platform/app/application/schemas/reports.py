"""Pydantic v2 request and response schemas for Reports Engine."""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class ReportSpecCreate(BaseModel):
    """Input payload for creating a new ReportSpec."""

    name: str = Field(..., min_length=1, max_length=200)
    category: str = Field("general", min_length=1, max_length=60)
    status: str = Field("draft", min_length=1, max_length=40)
    rows_generated: int = Field(0, ge=0, le=100_000_000)
    run_count: int = Field(0, ge=0, le=100_000_000)
    schedule_days: int = Field(7, ge=1, le=100_000_000)
    priority: int = Field(3, ge=1, le=5)
    notes: str = Field("", max_length=2000)
    tags: str = Field("", max_length=500)


class ReportSpecUpdate(BaseModel):
    """Partial update payload for modifying an existing ReportSpec."""

    name: str | None = Field(None, min_length=1, max_length=200)
    category: str | None = Field(None, min_length=1, max_length=60)
    status: str | None = Field(None, min_length=1, max_length=40)
    rows_generated: int | None = Field(None, ge=0, le=100_000_000)
    run_count: int | None = Field(None, ge=0, le=100_000_000)
    schedule_days: int | None = Field(None, ge=1, le=100_000_000)
    priority: int | None = Field(None, ge=1, le=5)
    notes: str | None = Field(None, max_length=2000)
    tags: str | None = Field(None, max_length=500)


class ReportSpecBulkCreate(BaseModel):
    """Payload for inserting up to 100 records in one batch."""

    items: list[ReportSpecCreate] = Field(..., min_length=1, max_length=100)


class ReportSpecBulkDelete(BaseModel):
    """Payload for deleting multiple records by id."""

    ids: list[int] = Field(..., min_length=1, max_length=200)


class ReportSpecStatusChange(BaseModel):
    """Payload for explicit status workflow transition."""

    status: str = Field(..., min_length=1, max_length=40)


class ReportSpecMetricAdvance(BaseModel):
    """Payload for incrementing or decrementing rows_generated."""

    delta: int = Field(1, ge=-100_000, le=100_000)


class ReportSpecResponse(BaseModel):
    """Output DTO representing a persisted ReportSpec."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    status: str
    rows_generated: int
    run_count: int
    schedule_days: int
    priority: int
    notes: str
    tags: str
    progress_percent: float
    is_target_met: bool
    created_at: str
    updated_at: str


class ReportSpecPageResponse(BaseModel):
    """Paginated listing envelope for ReportSpec queries."""

    items: list[ReportSpecResponse]
    total_items: int
    page: int
    page_size: int
    total_pages: int
    has_next: bool
    has_prev: bool


class ReportSpecSummaryResponse(BaseModel):
    """Aggregated analytics summary for Reports Engine."""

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
