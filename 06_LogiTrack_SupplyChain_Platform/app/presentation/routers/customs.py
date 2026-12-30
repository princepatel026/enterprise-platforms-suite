"""FastAPI router exposing CRUD, workflow, analytics, and export endpoints for Customs."""
from __future__ import annotations

from fastapi import APIRouter, Query, status
from fastapi.responses import PlainTextResponse

from app.application.schemas.customs import (
    CustomsClearanceBulkCreate,
    CustomsClearanceBulkDelete,
    CustomsClearanceCreate,
    CustomsClearanceMetricAdvance,
    CustomsClearancePageResponse,
    CustomsClearanceResponse,
    CustomsClearanceStatusChange,
    CustomsClearanceSummaryResponse,
    CustomsClearanceUpdate,
)
from app.application.services.customs import CustomsClearanceService
from app.domain.models.customs import CustomsClearance


def _to_response(item: CustomsClearance) -> CustomsClearanceResponse:
    return CustomsClearanceResponse(**item.to_dict())


def build_customs_router(service: CustomsClearanceService) -> APIRouter:
    router = APIRouter(prefix="/api/v1/customs", tags=["Customs"])

    @router.get("", response_model=CustomsClearancePageResponse)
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
    ) -> CustomsClearancePageResponse:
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
        return CustomsClearancePageResponse(
            items=[_to_response(i) for i in items],
            total_items=meta.total_items,
            page=meta.page,
            page_size=meta.page_size,
            total_pages=meta.total_pages,
            has_next=meta.has_next,
            has_prev=meta.has_prev,
        )

    @router.post("", response_model=CustomsClearanceResponse, status_code=status.HTTP_201_CREATED)
    def create_item(payload: CustomsClearanceCreate) -> CustomsClearanceResponse:
        return _to_response(service.create(payload))

    @router.post("/bulk", response_model=list[CustomsClearanceResponse], status_code=status.HTTP_201_CREATED)
    def bulk_create(payload: CustomsClearanceBulkCreate) -> list[CustomsClearanceResponse]:
        return [_to_response(i) for i in service.bulk_create(payload)]

    @router.post("/bulk-delete")
    def bulk_delete(payload: CustomsClearanceBulkDelete) -> dict[str, int]:
        return {"deleted_count": service.bulk_delete(payload.ids)}

    @router.get("/analytics/summary", response_model=CustomsClearanceSummaryResponse)
    def analytics_summary() -> CustomsClearanceSummaryResponse:
        return CustomsClearanceSummaryResponse(**service.summarize())

    @router.get("/analytics/top", response_model=list[CustomsClearanceResponse])
    def analytics_top(limit: int = Query(5, ge=1, le=50)) -> list[CustomsClearanceResponse]:
        return [_to_response(i) for i in service.top_performers(limit=limit)]

    @router.get("/analytics/distribution")
    def analytics_distribution() -> dict[str, int]:
        return service.completion_distribution()

    @router.get("/export", response_class=PlainTextResponse)
    def export_items(fmt: str = Query("json")) -> PlainTextResponse:
        content, media_type = service.export(fmt=fmt)
        return PlainTextResponse(content=content, media_type=media_type)

    @router.get("/{item_id}", response_model=CustomsClearanceResponse)
    def get_item(item_id: int) -> CustomsClearanceResponse:
        return _to_response(service.get(item_id))

    @router.put("/{item_id}", response_model=CustomsClearanceResponse)
    def update_item(item_id: int, payload: CustomsClearanceUpdate) -> CustomsClearanceResponse:
        return _to_response(service.update(item_id, payload))

    @router.post("/{item_id}/status", response_model=CustomsClearanceResponse)
    def change_status(item_id: int, payload: CustomsClearanceStatusChange) -> CustomsClearanceResponse:
        return _to_response(service.transition_status(item_id, payload.status))

    @router.post("/{item_id}/advance", response_model=CustomsClearanceResponse)
    def advance_metric(item_id: int, payload: CustomsClearanceMetricAdvance) -> CustomsClearanceResponse:
        return _to_response(service.advance_metric(item_id, payload.delta))

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_item(item_id: int) -> None:
        service.delete(item_id)

    return router
