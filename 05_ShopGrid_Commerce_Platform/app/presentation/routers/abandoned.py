"""FastAPI router exposing CRUD, workflow, analytics, and export endpoints for Abandoned Carts."""
from __future__ import annotations

from fastapi import APIRouter, Query, status
from fastapi.responses import PlainTextResponse

from app.application.schemas.abandoned import (
    AbandonedCartBulkCreate,
    AbandonedCartBulkDelete,
    AbandonedCartCreate,
    AbandonedCartMetricAdvance,
    AbandonedCartPageResponse,
    AbandonedCartResponse,
    AbandonedCartStatusChange,
    AbandonedCartSummaryResponse,
    AbandonedCartUpdate,
)
from app.application.services.abandoned import AbandonedCartService
from app.domain.models.abandoned import AbandonedCart


def _to_response(item: AbandonedCart) -> AbandonedCartResponse:
    return AbandonedCartResponse(**item.to_dict())


def build_abandoned_router(service: AbandonedCartService) -> APIRouter:
    router = APIRouter(prefix="/api/v1/abandoned", tags=["Abandoned Carts"])

    @router.get("", response_model=AbandonedCartPageResponse)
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
    ) -> AbandonedCartPageResponse:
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
        return AbandonedCartPageResponse(
            items=[_to_response(i) for i in items],
            total_items=meta.total_items,
            page=meta.page,
            page_size=meta.page_size,
            total_pages=meta.total_pages,
            has_next=meta.has_next,
            has_prev=meta.has_prev,
        )

    @router.post("", response_model=AbandonedCartResponse, status_code=status.HTTP_201_CREATED)
    def create_item(payload: AbandonedCartCreate) -> AbandonedCartResponse:
        return _to_response(service.create(payload))

    @router.post("/bulk", response_model=list[AbandonedCartResponse], status_code=status.HTTP_201_CREATED)
    def bulk_create(payload: AbandonedCartBulkCreate) -> list[AbandonedCartResponse]:
        return [_to_response(i) for i in service.bulk_create(payload)]

    @router.post("/bulk-delete")
    def bulk_delete(payload: AbandonedCartBulkDelete) -> dict[str, int]:
        return {"deleted_count": service.bulk_delete(payload.ids)}

    @router.get("/analytics/summary", response_model=AbandonedCartSummaryResponse)
    def analytics_summary() -> AbandonedCartSummaryResponse:
        return AbandonedCartSummaryResponse(**service.summarize())

    @router.get("/analytics/top", response_model=list[AbandonedCartResponse])
    def analytics_top(limit: int = Query(5, ge=1, le=50)) -> list[AbandonedCartResponse]:
        return [_to_response(i) for i in service.top_performers(limit=limit)]

    @router.get("/analytics/distribution")
    def analytics_distribution() -> dict[str, int]:
        return service.completion_distribution()

    @router.get("/export", response_class=PlainTextResponse)
    def export_items(fmt: str = Query("json")) -> PlainTextResponse:
        content, media_type = service.export(fmt=fmt)
        return PlainTextResponse(content=content, media_type=media_type)

    @router.get("/{item_id}", response_model=AbandonedCartResponse)
    def get_item(item_id: int) -> AbandonedCartResponse:
        return _to_response(service.get(item_id))

    @router.put("/{item_id}", response_model=AbandonedCartResponse)
    def update_item(item_id: int, payload: AbandonedCartUpdate) -> AbandonedCartResponse:
        return _to_response(service.update(item_id, payload))

    @router.post("/{item_id}/status", response_model=AbandonedCartResponse)
    def change_status(item_id: int, payload: AbandonedCartStatusChange) -> AbandonedCartResponse:
        return _to_response(service.transition_status(item_id, payload.status))

    @router.post("/{item_id}/advance", response_model=AbandonedCartResponse)
    def advance_metric(item_id: int, payload: AbandonedCartMetricAdvance) -> AbandonedCartResponse:
        return _to_response(service.advance_metric(item_id, payload.delta))

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_item(item_id: int) -> None:
        service.delete(item_id)

    return router
