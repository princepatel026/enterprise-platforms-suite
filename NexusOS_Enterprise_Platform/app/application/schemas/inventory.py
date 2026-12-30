"""Pydantic v2 request and response schemas for Inventory Registry."""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class InventoryItemCreate(BaseModel):
    """Input payload for creating a new InventoryItem."""

    name: str = Field(..., min_length=1, max_length=200)
    category: str = Field("general", min_length=1, max_length=60)
    status: str = Field("in_stock", min_length=1, max_length=40)
    quantity: int = Field(0, ge=0, le=100_000_000)
    unit_cost_cents: int = Field(0, ge=0, le=100_000_000)
    reorder_level: int = Field(10, ge=1, le=100_000_000)
    priority: int = Field(3, ge=1, le=5)
    notes: str = Field("", max_length=2000)
    tags: str = Field("", max_length=500)


class InventoryItemUpdate(BaseModel):
    """Partial update payload for modifying an existing InventoryItem."""

    name: str | None = Field(None, min_length=1, max_length=200)
    category: str | None = Field(None, min_length=1, max_length=60)
    status: str | None = Field(None, min_length=1, max_length=40)
    quantity: int | None = Field(None, ge=0, le=100_000_000)
    unit_cost_cents: int | None = Field(None, ge=0, le=100_000_000)
    reorder_level: int | None = Field(None, ge=1, le=100_000_000)
    priority: int | None = Field(None, ge=1, le=5)
    notes: str | None = Field(None, max_length=2000)
    tags: str | None = Field(None, max_length=500)


class InventoryItemBulkCreate(BaseModel):
    """Payload for inserting up to 100 records in one batch."""

    items: list[InventoryItemCreate] = Field(..., min_length=1, max_length=100)


class InventoryItemBulkDelete(BaseModel):
    """Payload for deleting multiple records by id."""

    ids: list[int] = Field(..., min_length=1, max_length=200)


class InventoryItemStatusChange(BaseModel):
    """Payload for explicit status workflow transition."""

    status: str = Field(..., min_length=1, max_length=40)


class InventoryItemMetricAdvance(BaseModel):
    """Payload for incrementing or decrementing quantity."""

    delta: int = Field(1, ge=-100_000, le=100_000)


class InventoryItemResponse(BaseModel):
    """Output DTO representing a persisted InventoryItem."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    status: str
    quantity: int
    unit_cost_cents: int
    reorder_level: int
    priority: int
    notes: str
    tags: str
    progress_percent: float
    is_target_met: bool
    created_at: str
    updated_at: str


class InventoryItemPageResponse(BaseModel):
    """Paginated listing envelope for InventoryItem queries."""

    items: list[InventoryItemResponse]
    total_items: int
    page: int
    page_size: int
    total_pages: int
    has_next: bool
    has_prev: bool


class InventoryItemSummaryResponse(BaseModel):
    """Aggregated analytics summary for Inventory Registry."""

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
