"""FastAPI router exposing CRUD, workflow, analytics, and export endpoints for Support Helpdesk."""
from __future__ import annotations

from fastapi import APIRouter, Query, status
from fastapi.responses import PlainTextResponse

from app.application.schemas.tickets import (
    SupportTicketBulkCreate,
    SupportTicketBulkDelete,
    SupportTicketCreate,
    SupportTicketMetricAdvance,
    SupportTicketPageResponse,
    SupportTicketResponse,
    SupportTicketStatusChange,
    SupportTicketSummaryResponse,
    SupportTicketUpdate,
)
from app.application.services.tickets import SupportTicketService
from app.domain.models.tickets import SupportTicket


def _to_response(item: SupportTicket) -> SupportTicketResponse:
    return SupportTicketResponse(**item.to_dict())


def build_tickets_router(service: SupportTicketService) -> APIRouter:
    router = APIRouter(prefix="/api/v1/tickets", tags=["Support Helpdesk"])

    @router.get("", response_model=SupportTicketPageResponse)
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
    ) -> SupportTicketPageResponse:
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
        return SupportTicketPageResponse(
            items=[_to_response(i) for i in items],
            total_items=meta.total_items,
            page=meta.page,
            page_size=meta.page_size,
            total_pages=meta.total_pages,
            has_next=meta.has_next,
            has_prev=meta.has_prev,
        )

    @router.post("", response_model=SupportTicketResponse, status_code=status.HTTP_201_CREATED)
    def create_item(payload: SupportTicketCreate) -> SupportTicketResponse:
        return _to_response(service.create(payload))

    @router.post("/bulk", response_model=list[SupportTicketResponse], status_code=status.HTTP_201_CREATED)
    def bulk_create(payload: SupportTicketBulkCreate) -> list[SupportTicketResponse]:
        return [_to_response(i) for i in service.bulk_create(payload)]

    @router.post("/bulk-delete")
    def bulk_delete(payload: SupportTicketBulkDelete) -> dict[str, int]:
        return {"deleted_count": service.bulk_delete(payload.ids)}

    @router.get("/analytics/summary", response_model=SupportTicketSummaryResponse)
    def analytics_summary() -> SupportTicketSummaryResponse:
        return SupportTicketSummaryResponse(**service.summarize())

    @router.get("/analytics/top", response_model=list[SupportTicketResponse])
    def analytics_top(limit: int = Query(5, ge=1, le=50)) -> list[SupportTicketResponse]:
        return [_to_response(i) for i in service.top_performers(limit=limit)]

    @router.get("/analytics/distribution")
    def analytics_distribution() -> dict[str, int]:
        return service.completion_distribution()

    @router.get("/export", response_class=PlainTextResponse)
    def export_items(fmt: str = Query("json")) -> PlainTextResponse:
        content, media_type = service.export(fmt=fmt)
        return PlainTextResponse(content=content, media_type=media_type)

    @router.get("/{item_id}", response_model=SupportTicketResponse)
    def get_item(item_id: int) -> SupportTicketResponse:
        return _to_response(service.get(item_id))

    @router.put("/{item_id}", response_model=SupportTicketResponse)
    def update_item(item_id: int, payload: SupportTicketUpdate) -> SupportTicketResponse:
        return _to_response(service.update(item_id, payload))

    @router.post("/{item_id}/status", response_model=SupportTicketResponse)
    def change_status(item_id: int, payload: SupportTicketStatusChange) -> SupportTicketResponse:
        return _to_response(service.transition_status(item_id, payload.status))

    @router.post("/{item_id}/advance", response_model=SupportTicketResponse)
    def advance_metric(item_id: int, payload: SupportTicketMetricAdvance) -> SupportTicketResponse:
        return _to_response(service.advance_metric(item_id, payload.delta))

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_item(item_id: int) -> None:
        service.delete(item_id)

    return router
