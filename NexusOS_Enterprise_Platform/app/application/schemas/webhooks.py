"""Pydantic v2 request and response schemas for Webhook Manager."""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class WebhookSubCreate(BaseModel):
    """Input payload for creating a new WebhookSub."""

    name: str = Field(..., min_length=1, max_length=200)
    category: str = Field("general", min_length=1, max_length=60)
    status: str = Field("active", min_length=1, max_length=40)
    deliveries: int = Field(0, ge=0, le=100_000_000)
    failures: int = Field(0, ge=0, le=100_000_000)
    max_retries: int = Field(5, ge=1, le=100_000_000)
    priority: int = Field(3, ge=1, le=5)
    notes: str = Field("", max_length=2000)
    tags: str = Field("", max_length=500)


class WebhookSubUpdate(BaseModel):
    """Partial update payload for modifying an existing WebhookSub."""

    name: str | None = Field(None, min_length=1, max_length=200)
    category: str | None = Field(None, min_length=1, max_length=60)
    status: str | None = Field(None, min_length=1, max_length=40)
    deliveries: int | None = Field(None, ge=0, le=100_000_000)
    failures: int | None = Field(None, ge=0, le=100_000_000)
    max_retries: int | None = Field(None, ge=1, le=100_000_000)
    priority: int | None = Field(None, ge=1, le=5)
    notes: str | None = Field(None, max_length=2000)
    tags: str | None = Field(None, max_length=500)


class WebhookSubBulkCreate(BaseModel):
    """Payload for inserting up to 100 records in one batch."""

    items: list[WebhookSubCreate] = Field(..., min_length=1, max_length=100)


class WebhookSubBulkDelete(BaseModel):
    """Payload for deleting multiple records by id."""

    ids: list[int] = Field(..., min_length=1, max_length=200)


class WebhookSubStatusChange(BaseModel):
    """Payload for explicit status workflow transition."""

    status: str = Field(..., min_length=1, max_length=40)


class WebhookSubMetricAdvance(BaseModel):
    """Payload for incrementing or decrementing deliveries."""

    delta: int = Field(1, ge=-100_000, le=100_000)


class WebhookSubResponse(BaseModel):
    """Output DTO representing a persisted WebhookSub."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    status: str
    deliveries: int
    failures: int
    max_retries: int
    priority: int
    notes: str
    tags: str
    progress_percent: float
    is_target_met: bool
    created_at: str
    updated_at: str


class WebhookSubPageResponse(BaseModel):
    """Paginated listing envelope for WebhookSub queries."""

    items: list[WebhookSubResponse]
    total_items: int
    page: int
    page_size: int
    total_pages: int
    has_next: bool
    has_prev: bool


class WebhookSubSummaryResponse(BaseModel):
    """Aggregated analytics summary for Webhook Manager."""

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
