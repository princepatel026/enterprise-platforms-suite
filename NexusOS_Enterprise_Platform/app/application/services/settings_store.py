"""Application service orchestrating Workspace Settings use cases."""
from __future__ import annotations

from app.analytics.metrics.settings_store import WorkspaceSettingAnalytics
from app.application.schemas.settings_store import (
    WorkspaceSettingBulkCreate,
    WorkspaceSettingCreate,
    WorkspaceSettingUpdate,
)
from app.application.validators.settings_store import WorkspaceSettingValidator
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.core.pagination import PageMeta, PageRequest
from app.domain.events.settings_store import (
    build_bulk_created_event,
    build_created_event,
    build_deleted_event,
    build_metric_advanced_event,
    build_status_changed_event,
    build_updated_event,
)
from app.domain.models.settings_store import WorkspaceSetting
from app.domain.repositories.settings_store import WorkspaceSettingRepository
from app.infrastructure.exporters.settings_store import export_csv, export_json, export_markdown


class WorkspaceSettingService:
    """Use-case service for Workspace Settings, publishing domain events on mutations."""

    def __init__(self, repo: WorkspaceSettingRepository, event_bus: EventBus | None = None) -> None:
        self.repo = repo
        self.event_bus = event_bus

    def _emit(self, event) -> None:
        if self.event_bus is not None:
            self.event_bus.publish(event)

    def create(self, payload: WorkspaceSettingCreate) -> WorkspaceSetting:
        item = WorkspaceSetting(**payload.model_dump())
        WorkspaceSettingValidator.validate_entity(item)
        created = self.repo.create(item)
        self._emit(build_created_event(created))
        return created

    def bulk_create(self, payload: WorkspaceSettingBulkCreate) -> list[WorkspaceSetting]:
        entities = [
            WorkspaceSettingValidator.validate_entity(WorkspaceSetting(**row.model_dump()))
            for row in payload.items
        ]
        created = self.repo.bulk_create(entities)
        self._emit(build_bulk_created_event(len(created)))
        return created

    def get(self, item_id: int) -> WorkspaceSetting:
        item = self.repo.get_by_id(item_id)
        if item is None:
            raise NotFoundError(f"WorkspaceSetting with id {item_id} not found.")
        return item

    def list_page(
        self,
        *,
        search: str | None = None,
        status: str | None = None,
        category: str | None = None,
        min_priority: int | None = None,
        max_priority: int | None = None,
        sort_by: str = "id",
        descending: bool = True,
        page: int = 1,
        page_size: int = 50,
    ) -> tuple[list[WorkspaceSetting], PageMeta]:
        sort_col = WorkspaceSettingValidator.validate_sort_field(sort_by)
        req = PageRequest(page=page, page_size=page_size)
        items = self.repo.list_items(
            search=search,
            status=status,
            category=category,
            min_priority=min_priority,
            max_priority=max_priority,
            sort_by=sort_col,
            descending=descending,
            limit=req.page_size,
            offset=req.offset,
        )
        total = self.repo.count_items(search=search, status=status, category=category)
        return items, PageMeta(page=req.page, page_size=req.page_size, total_items=total)

    def update(self, item_id: int, payload: WorkspaceSettingUpdate) -> WorkspaceSetting:
        item = self.get(item_id)
        updates = payload.model_dump(exclude_unset=True)
        changed: list[str] = []
        for field_name, value in updates.items():
            if value is not None:
                setattr(item, field_name, value)
                changed.append(field_name)
        WorkspaceSettingValidator.validate_entity(item)
        item.touch()
        saved = self.repo.update(item)
        self._emit(build_updated_event(saved, changed))
        return saved

    def transition_status(self, item_id: int, new_status: str) -> WorkspaceSetting:
        item = self.get(item_id)
        old_status = item.status
        validated = WorkspaceSettingValidator.validate_status(new_status)
        item.transition_status(validated)
        saved = self.repo.update(item)
        self._emit(build_status_changed_event(saved, old_status, validated))
        return saved

    def advance_metric(self, item_id: int, delta: int = 1) -> WorkspaceSetting:
        item = self.get(item_id)
        try:
            item.advance_metric(delta)
        except ValueError as exc:
            raise ValidationError(str(exc)) from exc
        saved = self.repo.update(item)
        self._emit(build_metric_advanced_event(saved, delta))
        return saved

    def delete(self, item_id: int) -> None:
        if not self.repo.delete(item_id):
            raise NotFoundError(f"WorkspaceSetting with id {item_id} not found.")
        self._emit(build_deleted_event(item_id))

    def bulk_delete(self, ids: list[int]) -> int:
        return self.repo.bulk_delete(ids)

    def summarize(self) -> dict:
        return WorkspaceSettingAnalytics.summarize(self.repo.list_all())

    def top_performers(self, limit: int = 5) -> list[WorkspaceSetting]:
        return WorkspaceSettingAnalytics.top_performers(self.repo.list_all(), limit=limit)

    def completion_distribution(self) -> dict[str, int]:
        return WorkspaceSettingAnalytics.completion_distribution(self.repo.list_all())

    def export(self, fmt: str = "json") -> tuple[str, str]:
        items = self.repo.list_all()
        fmt_norm = fmt.strip().lower()
        if fmt_norm == "csv":
            return export_csv(items), "text/csv"
        if fmt_norm == "md" or fmt_norm == "markdown":
            return export_markdown(items), "text/markdown"
        if fmt_norm == "json":
            return export_json(items), "application/json"
        raise ValidationError(f"Unsupported export format '{fmt}'. Use json, csv, or md.")
