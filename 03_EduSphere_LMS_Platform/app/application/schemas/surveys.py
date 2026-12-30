"""Pydantic v2 request and response schemas for Course Surveys."""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class CourseSurveyCreate(BaseModel):
    """Input payload for creating a new CourseSurvey."""

    name: str = Field(..., min_length=1, max_length=200)
    category: str = Field("general", min_length=1, max_length=60)
    status: str = Field("planned", min_length=1, max_length=40)
    metric_value: int = Field(0, ge=0, le=100_000_000)
    secondary_value: int = Field(0, ge=0, le=100_000_000)
    target_value: int = Field(92, ge=1, le=100_000_000)
    priority: int = Field(3, ge=1, le=5)
    notes: str = Field("", max_length=2000)
    tags: str = Field("", max_length=500)


class CourseSurveyUpdate(BaseModel):
    """Partial update payload for modifying an existing CourseSurvey."""

    name: str | None = Field(None, min_length=1, max_length=200)
    category: str | None = Field(None, min_length=1, max_length=60)
    status: str | None = Field(None, min_length=1, max_length=40)
    metric_value: int | None = Field(None, ge=0, le=100_000_000)
    secondary_value: int | None = Field(None, ge=0, le=100_000_000)
    target_value: int | None = Field(None, ge=1, le=100_000_000)
    priority: int | None = Field(None, ge=1, le=5)
    notes: str | None = Field(None, max_length=2000)
    tags: str | None = Field(None, max_length=500)


class CourseSurveyBulkCreate(BaseModel):
    """Payload for inserting up to 100 records in one batch."""

    items: list[CourseSurveyCreate] = Field(..., min_length=1, max_length=100)


class CourseSurveyBulkDelete(BaseModel):
    """Payload for deleting multiple records by id."""

    ids: list[int] = Field(..., min_length=1, max_length=200)


class CourseSurveyStatusChange(BaseModel):
    """Payload for explicit status workflow transition."""

    status: str = Field(..., min_length=1, max_length=40)


class CourseSurveyMetricAdvance(BaseModel):
    """Payload for incrementing or decrementing metric_value."""

    delta: int = Field(1, ge=-100_000, le=100_000)


class CourseSurveyResponse(BaseModel):
    """Output DTO representing a persisted CourseSurvey."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    status: str
    metric_value: int
    secondary_value: int
    target_value: int
    priority: int
    notes: str
    tags: str
    progress_percent: float
    is_target_met: bool
    created_at: str
    updated_at: str


class CourseSurveyPageResponse(BaseModel):
    """Paginated listing envelope for CourseSurvey queries."""

    items: list[CourseSurveyResponse]
    total_items: int
    page: int
    page_size: int
    total_pages: int
    has_next: bool
    has_prev: bool


class CourseSurveySummaryResponse(BaseModel):
    """Aggregated analytics summary for Course Surveys."""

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
