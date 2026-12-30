"""FastAPI router exposing CRUD, workflow, analytics, and export endpoints for Attendance."""
from __future__ import annotations

from fastapi import APIRouter, Query, status
from fastapi.responses import PlainTextResponse

from app.application.schemas.attendance import (
    WorkAttendanceBulkCreate,
    WorkAttendanceBulkDelete,
    WorkAttendanceCreate,
    WorkAttendanceMetricAdvance,
    WorkAttendancePageResponse,
    WorkAttendanceResponse,
    WorkAttendanceStatusChange,
    WorkAttendanceSummaryResponse,
    WorkAttendanceUpdate,
)
from app.application.services.attendance import WorkAttendanceService
from app.domain.models.attendance import WorkAttendance


def _to_response(item: WorkAttendance) -> WorkAttendanceResponse:
    return WorkAttendanceResponse(**item.to_dict())


def build_attendance_router(service: WorkAttendanceService) -> APIRouter:
    router = APIRouter(prefix="/api/v1/attendance", tags=["Attendance"])

    @router.get("", response_model=WorkAttendancePageResponse)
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
    ) -> WorkAttendancePageResponse:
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
        return WorkAttendancePageResponse(
            items=[_to_response(i) for i in items],
            total_items=meta.total_items,
            page=meta.page,
            page_size=meta.page_size,
            total_pages=meta.total_pages,
            has_next=meta.has_next,
            has_prev=meta.has_prev,
        )

    @router.post("", response_model=WorkAttendanceResponse, status_code=status.HTTP_201_CREATED)
    def create_item(payload: WorkAttendanceCreate) -> WorkAttendanceResponse:
        return _to_response(service.create(payload))

    @router.post("/bulk", response_model=list[WorkAttendanceResponse], status_code=status.HTTP_201_CREATED)
    def bulk_create(payload: WorkAttendanceBulkCreate) -> list[WorkAttendanceResponse]:
        return [_to_response(i) for i in service.bulk_create(payload)]

    @router.post("/bulk-delete")
    def bulk_delete(payload: WorkAttendanceBulkDelete) -> dict[str, int]:
        return {"deleted_count": service.bulk_delete(payload.ids)}

    @router.get("/analytics/summary", response_model=WorkAttendanceSummaryResponse)
    def analytics_summary() -> WorkAttendanceSummaryResponse:
        return WorkAttendanceSummaryResponse(**service.summarize())

    @router.get("/analytics/top", response_model=list[WorkAttendanceResponse])
    def analytics_top(limit: int = Query(5, ge=1, le=50)) -> list[WorkAttendanceResponse]:
        return [_to_response(i) for i in service.top_performers(limit=limit)]

    @router.get("/analytics/distribution")
    def analytics_distribution() -> dict[str, int]:
        return service.completion_distribution()

    @router.get("/export", response_class=PlainTextResponse)
    def export_items(fmt: str = Query("json")) -> PlainTextResponse:
        content, media_type = service.export(fmt=fmt)
        return PlainTextResponse(content=content, media_type=media_type)

    @router.get("/{item_id}", response_model=WorkAttendanceResponse)
    def get_item(item_id: int) -> WorkAttendanceResponse:
        return _to_response(service.get(item_id))

    @router.put("/{item_id}", response_model=WorkAttendanceResponse)
    def update_item(item_id: int, payload: WorkAttendanceUpdate) -> WorkAttendanceResponse:
        return _to_response(service.update(item_id, payload))

    @router.post("/{item_id}/status", response_model=WorkAttendanceResponse)
    def change_status(item_id: int, payload: WorkAttendanceStatusChange) -> WorkAttendanceResponse:
        return _to_response(service.transition_status(item_id, payload.status))

    @router.post("/{item_id}/advance", response_model=WorkAttendanceResponse)
    def advance_metric(item_id: int, payload: WorkAttendanceMetricAdvance) -> WorkAttendanceResponse:
        return _to_response(service.advance_metric(item_id, payload.delta))

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_item(item_id: int) -> None:
        service.delete(item_id)

    return router
