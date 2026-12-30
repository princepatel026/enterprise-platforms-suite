"""FastAPI router exposing CRUD, workflow, analytics, and export endpoints for Incidents."""
from __future__ import annotations

from fastapi import APIRouter, Query, status
from fastapi.responses import PlainTextResponse

from app.application.schemas.incidents import (
    SecIncidentBulkCreate,
    SecIncidentBulkDelete,
    SecIncidentCreate,
    SecIncidentMetricAdvance,
    SecIncidentPageResponse,
    SecIncidentResponse,
    SecIncidentStatusChange,
    SecIncidentSummaryResponse,
    SecIncidentUpdate,
)
from app.application.services.incidents import SecIncidentService
from app.domain.models.incidents import SecIncident


def _to_response(item: SecIncident) -> SecIncidentResponse:
    return SecIncidentResponse(**item.to_dict())


def build_incidents_router(service: SecIncidentService) -> APIRouter:
    router = APIRouter(prefix="/api/v1/incidents", tags=["Incidents"])

    @router.get("", response_model=SecIncidentPageResponse)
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
    ) -> SecIncidentPageResponse:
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
        return SecIncidentPageResponse(
            items=[_to_response(i) for i in items],
            total_items=meta.total_items,
            page=meta.page,
            page_size=meta.page_size,
            total_pages=meta.total_pages,
            has_next=meta.has_next,
            has_prev=meta.has_prev,
        )

    @router.post("", response_model=SecIncidentResponse, status_code=status.HTTP_201_CREATED)
    def create_item(payload: SecIncidentCreate) -> SecIncidentResponse:
        return _to_response(service.create(payload))

    @router.post("/bulk", response_model=list[SecIncidentResponse], status_code=status.HTTP_201_CREATED)
    def bulk_create(payload: SecIncidentBulkCreate) -> list[SecIncidentResponse]:
        return [_to_response(i) for i in service.bulk_create(payload)]

    @router.post("/bulk-delete")
    def bulk_delete(payload: SecIncidentBulkDelete) -> dict[str, int]:
        return {"deleted_count": service.bulk_delete(payload.ids)}

    @router.get("/analytics/summary", response_model=SecIncidentSummaryResponse)
    def analytics_summary() -> SecIncidentSummaryResponse:
        return SecIncidentSummaryResponse(**service.summarize())

    @router.get("/analytics/top", response_model=list[SecIncidentResponse])
    def analytics_top(limit: int = Query(5, ge=1, le=50)) -> list[SecIncidentResponse]:
        return [_to_response(i) for i in service.top_performers(limit=limit)]

    @router.get("/analytics/distribution")
    def analytics_distribution() -> dict[str, int]:
        return service.completion_distribution()

    @router.get("/export", response_class=PlainTextResponse)
    def export_items(fmt: str = Query("json")) -> PlainTextResponse:
        content, media_type = service.export(fmt=fmt)
        return PlainTextResponse(content=content, media_type=media_type)

    @router.get("/{item_id}", response_model=SecIncidentResponse)
    def get_item(item_id: int) -> SecIncidentResponse:
        return _to_response(service.get(item_id))

    @router.put("/{item_id}", response_model=SecIncidentResponse)
    def update_item(item_id: int, payload: SecIncidentUpdate) -> SecIncidentResponse:
        return _to_response(service.update(item_id, payload))

    @router.post("/{item_id}/status", response_model=SecIncidentResponse)
    def change_status(item_id: int, payload: SecIncidentStatusChange) -> SecIncidentResponse:
        return _to_response(service.transition_status(item_id, payload.status))

    @router.post("/{item_id}/advance", response_model=SecIncidentResponse)
    def advance_metric(item_id: int, payload: SecIncidentMetricAdvance) -> SecIncidentResponse:
        return _to_response(service.advance_metric(item_id, payload.delta))

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_item(item_id: int) -> None:
        service.delete(item_id)

    return router
