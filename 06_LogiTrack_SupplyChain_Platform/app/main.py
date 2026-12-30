"""LogiTrack SupplyChain Platform FastAPI application factory."""
from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse

from app.application.registry import (
    MODULE_CATALOG,
    PlatformContainer,
    build_platform_container,
    seed_demo_data,
)
from app.core.config import settings
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NexusError
from app.presentation.dashboard import PORTAL_HTML


def build_container(db_path: Path | None = None) -> PlatformContainer:
    db = DatabaseManager(db_path or settings.db_path)
    bus = EventBus()
    return build_platform_container(db=db, event_bus=bus)


def create_app(db_path: Path | None = None) -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        version=settings.version,
        description="Unified 8-layer, 28-module enterprise productivity, finance, wellness, knowledge, and operations platform.",
    )
    container = build_container(db_path=db_path)
    app.state.container = container

    @app.exception_handler(NexusError)
    async def handle_nexus_error(_: Request, exc: NexusError) -> JSONResponse:
        return JSONResponse(status_code=exc.status_code, content=exc.to_dict())

    @app.get("/", response_class=HTMLResponse, include_in_schema=False)
    def portal() -> str:
        return PORTAL_HTML

    @app.get("/health", tags=["Platform"])
    def health() -> dict:
        return {
            "status": "ok" if container.db.health_check() else "degraded",
            "app": settings.app_name,
            "version": settings.version,
            "modules_loaded": len(container.services),
        }

    @app.get("/api/v1/platform/modules", tags=["Platform"])
    def list_modules() -> list[dict]:
        return MODULE_CATALOG

    @app.get("/api/v1/platform/overview", tags=["Platform"])
    def platform_overview() -> dict:
        summaries = {k: s.summarize() for k, s in container.services.items()}
        total_records = sum(v["total_items"] for v in summaries.values())
        return {
            "total_modules": len(summaries),
            "total_records": total_records,
            "recent_events": len(container.event_bus.recent(100)),
            "modules": summaries,
        }

    @app.post("/api/v1/platform/seed", tags=["Platform"])
    def seed() -> dict[str, int]:
        return {"inserted": seed_demo_data(container.services)}

    for router in container.routers:
        app.include_router(router)

    return app


app = create_app()
