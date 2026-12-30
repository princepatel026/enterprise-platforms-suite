"""Pydantic v2 request and response schemas for Reading Tracker."""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class BookRecordCreate(BaseModel):
    """Input payload for creating a new BookRecord."""

    name: str = Field(..., min_length=1, max_length=200)
    category: str = Field("general", min_length=1, max_length=60)
    status: str = Field("to_read", min_length=1, max_length=40)
    pages_read: int = Field(0, ge=0, le=100_000_000)
    rating: int = Field(0, ge=0, le=100_000_000)
    total_pages: int = Field(300, ge=1, le=100_000_000)
    priority: int = Field(3, ge=1, le=5)
    notes: str = Field("", max_length=2000)
    tags: str = Field("", max_length=500)


class BookRecordUpdate(BaseModel):
    """Partial update payload for modifying an existing BookRecord."""

    name: str | None = Field(None, min_length=1, max_length=200)
    category: str | None = Field(None, min_length=1, max_length=60)
    status: str | None = Field(None, min_length=1, max_length=40)
    pages_read: int | None = Field(None, ge=0, le=100_000_000)
    rating: int | None = Field(None, ge=0, le=100_000_000)
    total_pages: int | None = Field(None, ge=1, le=100_000_000)
    priority: int | None = Field(None, ge=1, le=5)
    notes: str | None = Field(None, max_length=2000)
    tags: str | None = Field(None, max_length=500)


class BookRecordBulkCreate(BaseModel):
    """Payload for inserting up to 100 records in one batch."""

    items: list[BookRecordCreate] = Field(..., min_length=1, max_length=100)


class BookRecordBulkDelete(BaseModel):
    """Payload for deleting multiple records by id."""

    ids: list[int] = Field(..., min_length=1, max_length=200)


class BookRecordStatusChange(BaseModel):
    """Payload for explicit status workflow transition."""

    status: str = Field(..., min_length=1, max_length=40)


class BookRecordMetricAdvance(BaseModel):
    """Payload for incrementing or decrementing pages_read."""

    delta: int = Field(1, ge=-100_000, le=100_000)


class BookRecordResponse(BaseModel):
    """Output DTO representing a persisted BookRecord."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    status: str
    pages_read: int
    rating: int
    total_pages: int
    priority: int
    notes: str
    tags: str
    progress_percent: float
    is_target_met: bool
    created_at: str
    updated_at: str


class BookRecordPageResponse(BaseModel):
    """Paginated listing envelope for BookRecord queries."""

    items: list[BookRecordResponse]
    total_items: int
    page: int
    page_size: int
    total_pages: int
    has_next: bool
    has_prev: bool


class BookRecordSummaryResponse(BaseModel):
    """Aggregated analytics summary for Reading Tracker."""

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
