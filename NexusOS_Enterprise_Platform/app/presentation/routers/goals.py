"""FastAPI router exposing CRUD, workflow, analytics, and export endpoints for Goal & Milestone Planner."""
from __future__ import annotations

from fastapi import APIRouter, Query, status
from fastapi.responses import PlainTextResponse

from app.application.schemas.goals import (
    GoalBulkCreate,
    GoalBulkDelete,
    GoalCreate,
    GoalMetricAdvance,
    GoalPageResponse,
    GoalResponse,
    GoalStatusChange,
    GoalSummaryResponse,
    GoalUpdate,
)
from app.application.services.goals import GoalService
from app.domain.models.goals import Goal


def _to_response(item: Goal) -> GoalResponse:
    return GoalResponse(**item.to_dict())


def build_goals_router(service: GoalService) -> APIRouter:
    router = APIRouter(prefix="/api/v1/goals", tags=["Goal & Milestone Planner"])

    @router.get("", response_model=GoalPageResponse)
    def list_items(
        search: str | None = Query(None),
        status_filter: str | None = Query(None, alias="status"),
        category: str | None = Query(None),
        min_priority: int | None = Query(None, ge=1, le=5),
        max_priority: int | None = Query(None, ge=1, le=5),
        sort_by: str = Query("id"),
        descending: bool = Query(True),
        page: int = Query(1, ge=1),
        page_size: int = Query(50, ge=1, le=250),
    ) -> GoalPageResponse:
        items, meta = service.list_page(
            search=search,
            status=status_filter,
            category=category,
            min_priority=min_priority,
            max_priority=max_priority,
            sort_by=sort_by,
            descending=descending,
            page=page,
            page_size=page_size,
        )
        return GoalPageResponse(
            items=[_to_response(i) for i in items],
            total_items=meta.total_items,
            page=meta.page,
            page_size=meta.page_size,
            total_pages=meta.total_pages,
            has_next=meta.has_next,
            has_prev=meta.has_prev,
        )

    @router.post("", response_model=GoalResponse, status_code=status.HTTP_201_CREATED)
    def create_item(payload: GoalCreate) -> GoalResponse:
        return _to_response(service.create(payload))

    @router.post("/bulk", response_model=list[GoalResponse], status_code=status.HTTP_201_CREATED)
    def bulk_create(payload: GoalBulkCreate) -> list[GoalResponse]:
        return [_to_response(i) for i in service.bulk_create(payload)]

    @router.post("/bulk-delete")
    def bulk_delete(payload: GoalBulkDelete) -> dict[str, int]:
        return {"deleted_count": service.bulk_delete(payload.ids)}

    @router.get("/analytics/summary", response_model=GoalSummaryResponse)
    def analytics_summary() -> GoalSummaryResponse:
        return GoalSummaryResponse(**service.summarize())

    @router.get("/analytics/top", response_model=list[GoalResponse])
    def analytics_top(limit: int = Query(5, ge=1, le=50)) -> list[GoalResponse]:
        return [_to_response(i) for i in service.top_performers(limit=limit)]

    @router.get("/analytics/distribution")
    def analytics_distribution() -> dict[str, int]:
        return service.completion_distribution()

    @router.get("/export", response_class=PlainTextResponse)
    def export_items(fmt: str = Query("json")) -> PlainTextResponse:
        content, media_type = service.export(fmt=fmt)
        return PlainTextResponse(content=content, media_type=media_type)

    @router.get("/{item_id}", response_model=GoalResponse)
    def get_item(item_id: int) -> GoalResponse:
        return _to_response(service.get(item_id))

    @router.put("/{item_id}", response_model=GoalResponse)
    def update_item(item_id: int, payload: GoalUpdate) -> GoalResponse:
        return _to_response(service.update(item_id, payload))

    @router.post("/{item_id}/status", response_model=GoalResponse)
    def change_status(item_id: int, payload: GoalStatusChange) -> GoalResponse:
        return _to_response(service.transition_status(item_id, payload.status))

    @router.post("/{item_id}/advance", response_model=GoalResponse)
    def advance_metric(item_id: int, payload: GoalMetricAdvance) -> GoalResponse:
        return _to_response(service.advance_metric(item_id, payload.delta))

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_item(item_id: int) -> None:
        service.delete(item_id)

    return router
