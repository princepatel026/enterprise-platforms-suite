"""FastAPI router exposing CRUD, workflow, analytics, and export endpoints for Fuel Logs."""
from __future__ import annotations

from fastapi import APIRouter, Query, status
from fastapi.responses import PlainTextResponse

from app.application.schemas.fuel_logs import (
    FuelEntryBulkCreate,
    FuelEntryBulkDelete,
    FuelEntryCreate,
    FuelEntryMetricAdvance,
    FuelEntryPageResponse,
    FuelEntryResponse,
    FuelEntryStatusChange,
    FuelEntrySummaryResponse,
    FuelEntryUpdate,
)
from app.application.services.fuel_logs import FuelEntryService
from app.domain.models.fuel_logs import FuelEntry


def _to_response(item: FuelEntry) -> FuelEntryResponse:
    return FuelEntryResponse(**item.to_dict())


def build_fuel_logs_router(service: FuelEntryService) -> APIRouter:
    router = APIRouter(prefix="/api/v1/fuel_logs", tags=["Fuel Logs"])

    @router.get("", response_model=FuelEntryPageResponse)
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
    ) -> FuelEntryPageResponse:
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
        return FuelEntryPageResponse(
            items=[_to_response(i) for i in items],
            total_items=meta.total_items,
            page=meta.page,
            page_size=meta.page_size,
            total_pages=meta.total_pages,
            has_next=meta.has_next,
            has_prev=meta.has_prev,
        )

    @router.post("", response_model=FuelEntryResponse, status_code=status.HTTP_201_CREATED)
    def create_item(payload: FuelEntryCreate) -> FuelEntryResponse:
        return _to_response(service.create(payload))

    @router.post("/bulk", response_model=list[FuelEntryResponse], status_code=status.HTTP_201_CREATED)
    def bulk_create(payload: FuelEntryBulkCreate) -> list[FuelEntryResponse]:
        return [_to_response(i) for i in service.bulk_create(payload)]

    @router.post("/bulk-delete")
    def bulk_delete(payload: FuelEntryBulkDelete) -> dict[str, int]:
        return {"deleted_count": service.bulk_delete(payload.ids)}

    @router.get("/analytics/summary", response_model=FuelEntrySummaryResponse)
    def analytics_summary() -> FuelEntrySummaryResponse:
        return FuelEntrySummaryResponse(**service.summarize())

    @router.get("/analytics/top", response_model=list[FuelEntryResponse])
    def analytics_top(limit: int = Query(5, ge=1, le=50)) -> list[FuelEntryResponse]:
        return [_to_response(i) for i in service.top_performers(limit=limit)]

    @router.get("/analytics/distribution")
    def analytics_distribution() -> dict[str, int]:
        return service.completion_distribution()

    @router.get("/export", response_class=PlainTextResponse)
    def export_items(fmt: str = Query("json")) -> PlainTextResponse:
        content, media_type = service.export(fmt=fmt)
        return PlainTextResponse(content=content, media_type=media_type)

    @router.get("/{item_id}", response_model=FuelEntryResponse)
    def get_item(item_id: int) -> FuelEntryResponse:
        return _to_response(service.get(item_id))

    @router.put("/{item_id}", response_model=FuelEntryResponse)
    def update_item(item_id: int, payload: FuelEntryUpdate) -> FuelEntryResponse:
        return _to_response(service.update(item_id, payload))

    @router.post("/{item_id}/status", response_model=FuelEntryResponse)
    def change_status(item_id: int, payload: FuelEntryStatusChange) -> FuelEntryResponse:
        return _to_response(service.transition_status(item_id, payload.status))

    @router.post("/{item_id}/advance", response_model=FuelEntryResponse)
    def advance_metric(item_id: int, payload: FuelEntryMetricAdvance) -> FuelEntryResponse:
        return _to_response(service.advance_metric(item_id, payload.delta))

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_item(item_id: int) -> None:
        service.delete(item_id)

    return router
