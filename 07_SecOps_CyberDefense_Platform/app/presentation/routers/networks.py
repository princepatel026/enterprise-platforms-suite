"""FastAPI router exposing CRUD, workflow, analytics, and export endpoints for Network Zones."""
from __future__ import annotations

from fastapi import APIRouter, Query, status
from fastapi.responses import PlainTextResponse

from app.application.schemas.networks import (
    NetworkZoneBulkCreate,
    NetworkZoneBulkDelete,
    NetworkZoneCreate,
    NetworkZoneMetricAdvance,
    NetworkZonePageResponse,
    NetworkZoneResponse,
    NetworkZoneStatusChange,
    NetworkZoneSummaryResponse,
    NetworkZoneUpdate,
)
from app.application.services.networks import NetworkZoneService
from app.domain.models.networks import NetworkZone


def _to_response(item: NetworkZone) -> NetworkZoneResponse:
    return NetworkZoneResponse(**item.to_dict())


def build_networks_router(service: NetworkZoneService) -> APIRouter:
    router = APIRouter(prefix="/api/v1/networks", tags=["Network Zones"])

    @router.get("", response_model=NetworkZonePageResponse)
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
    ) -> NetworkZonePageResponse:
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
        return NetworkZonePageResponse(
            items=[_to_response(i) for i in items],
            total_items=meta.total_items,
            page=meta.page,
            page_size=meta.page_size,
            total_pages=meta.total_pages,
            has_next=meta.has_next,
            has_prev=meta.has_prev,
        )

    @router.post("", response_model=NetworkZoneResponse, status_code=status.HTTP_201_CREATED)
    def create_item(payload: NetworkZoneCreate) -> NetworkZoneResponse:
        return _to_response(service.create(payload))

    @router.post("/bulk", response_model=list[NetworkZoneResponse], status_code=status.HTTP_201_CREATED)
    def bulk_create(payload: NetworkZoneBulkCreate) -> list[NetworkZoneResponse]:
        return [_to_response(i) for i in service.bulk_create(payload)]

    @router.post("/bulk-delete")
    def bulk_delete(payload: NetworkZoneBulkDelete) -> dict[str, int]:
        return {"deleted_count": service.bulk_delete(payload.ids)}

    @router.get("/analytics/summary", response_model=NetworkZoneSummaryResponse)
    def analytics_summary() -> NetworkZoneSummaryResponse:
        return NetworkZoneSummaryResponse(**service.summarize())

    @router.get("/analytics/top", response_model=list[NetworkZoneResponse])
    def analytics_top(limit: int = Query(5, ge=1, le=50)) -> list[NetworkZoneResponse]:
        return [_to_response(i) for i in service.top_performers(limit=limit)]

    @router.get("/analytics/distribution")
    def analytics_distribution() -> dict[str, int]:
        return service.completion_distribution()

    @router.get("/export", response_class=PlainTextResponse)
    def export_items(fmt: str = Query("json")) -> PlainTextResponse:
        content, media_type = service.export(fmt=fmt)
        return PlainTextResponse(content=content, media_type=media_type)

    @router.get("/{item_id}", response_model=NetworkZoneResponse)
    def get_item(item_id: int) -> NetworkZoneResponse:
        return _to_response(service.get(item_id))

    @router.put("/{item_id}", response_model=NetworkZoneResponse)
    def update_item(item_id: int, payload: NetworkZoneUpdate) -> NetworkZoneResponse:
        return _to_response(service.update(item_id, payload))

    @router.post("/{item_id}/status", response_model=NetworkZoneResponse)
    def change_status(item_id: int, payload: NetworkZoneStatusChange) -> NetworkZoneResponse:
        return _to_response(service.transition_status(item_id, payload.status))

    @router.post("/{item_id}/advance", response_model=NetworkZoneResponse)
    def advance_metric(item_id: int, payload: NetworkZoneMetricAdvance) -> NetworkZoneResponse:
        return _to_response(service.advance_metric(item_id, payload.delta))

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_item(item_id: int) -> None:
        service.delete(item_id)

    return router
