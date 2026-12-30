"""FastAPI router exposing CRUD, workflow, analytics, and export endpoints for Hostel Rooms."""
from __future__ import annotations

from fastapi import APIRouter, Query, status
from fastapi.responses import PlainTextResponse

from app.application.schemas.hostels import (
    HostelRoomBulkCreate,
    HostelRoomBulkDelete,
    HostelRoomCreate,
    HostelRoomMetricAdvance,
    HostelRoomPageResponse,
    HostelRoomResponse,
    HostelRoomStatusChange,
    HostelRoomSummaryResponse,
    HostelRoomUpdate,
)
from app.application.services.hostels import HostelRoomService
from app.domain.models.hostels import HostelRoom


def _to_response(item: HostelRoom) -> HostelRoomResponse:
    return HostelRoomResponse(**item.to_dict())


def build_hostels_router(service: HostelRoomService) -> APIRouter:
    router = APIRouter(prefix="/api/v1/hostels", tags=["Hostel Rooms"])

    @router.get("", response_model=HostelRoomPageResponse)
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
    ) -> HostelRoomPageResponse:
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
        return HostelRoomPageResponse(
            items=[_to_response(i) for i in items],
            total_items=meta.total_items,
            page=meta.page,
            page_size=meta.page_size,
            total_pages=meta.total_pages,
            has_next=meta.has_next,
            has_prev=meta.has_prev,
        )

    @router.post("", response_model=HostelRoomResponse, status_code=status.HTTP_201_CREATED)
    def create_item(payload: HostelRoomCreate) -> HostelRoomResponse:
        return _to_response(service.create(payload))

    @router.post("/bulk", response_model=list[HostelRoomResponse], status_code=status.HTTP_201_CREATED)
    def bulk_create(payload: HostelRoomBulkCreate) -> list[HostelRoomResponse]:
        return [_to_response(i) for i in service.bulk_create(payload)]

    @router.post("/bulk-delete")
    def bulk_delete(payload: HostelRoomBulkDelete) -> dict[str, int]:
        return {"deleted_count": service.bulk_delete(payload.ids)}

    @router.get("/analytics/summary", response_model=HostelRoomSummaryResponse)
    def analytics_summary() -> HostelRoomSummaryResponse:
        return HostelRoomSummaryResponse(**service.summarize())

    @router.get("/analytics/top", response_model=list[HostelRoomResponse])
    def analytics_top(limit: int = Query(5, ge=1, le=50)) -> list[HostelRoomResponse]:
        return [_to_response(i) for i in service.top_performers(limit=limit)]

    @router.get("/analytics/distribution")
    def analytics_distribution() -> dict[str, int]:
        return service.completion_distribution()

    @router.get("/export", response_class=PlainTextResponse)
    def export_items(fmt: str = Query("json")) -> PlainTextResponse:
        content, media_type = service.export(fmt=fmt)
        return PlainTextResponse(content=content, media_type=media_type)

    @router.get("/{item_id}", response_model=HostelRoomResponse)
    def get_item(item_id: int) -> HostelRoomResponse:
        return _to_response(service.get(item_id))

    @router.put("/{item_id}", response_model=HostelRoomResponse)
    def update_item(item_id: int, payload: HostelRoomUpdate) -> HostelRoomResponse:
        return _to_response(service.update(item_id, payload))

    @router.post("/{item_id}/status", response_model=HostelRoomResponse)
    def change_status(item_id: int, payload: HostelRoomStatusChange) -> HostelRoomResponse:
        return _to_response(service.transition_status(item_id, payload.status))

    @router.post("/{item_id}/advance", response_model=HostelRoomResponse)
    def advance_metric(item_id: int, payload: HostelRoomMetricAdvance) -> HostelRoomResponse:
        return _to_response(service.advance_metric(item_id, payload.delta))

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_item(item_id: int) -> None:
        service.delete(item_id)

    return router
