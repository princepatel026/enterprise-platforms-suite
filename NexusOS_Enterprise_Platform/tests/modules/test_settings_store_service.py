"""Application service tests for Workspace Settings."""
from __future__ import annotations

import pytest

from app.application.schemas.settings_store import (
    WorkspaceSettingBulkCreate,
    WorkspaceSettingCreate,
    WorkspaceSettingUpdate,
)
from app.application.services.settings_store import WorkspaceSettingService
from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.core.exceptions import NotFoundError, ValidationError
from app.infrastructure.repositories.settings_store import SQLiteWorkspaceSettingRepository


def _make_service(tmp_path) -> tuple[WorkspaceSettingService, EventBus]:
    repo = SQLiteWorkspaceSettingRepository(DatabaseManager(tmp_path / "settings_store_svc.db"))
    bus = EventBus()
    return WorkspaceSettingService(repo=repo, event_bus=bus), bus


def test_settings_store_service_lifecycle_and_events(tmp_path) -> None:
    svc, bus = _make_service(tmp_path)
    created = svc.create(WorkspaceSettingCreate(**{'name': 'feature.dark_mode', 'category': 'ui', 'status': 'enabled', 'version_num': 2, 'change_count': 3, 'rollout_pct': 100, 'priority': 2, 'notes': 'Default enabled'}))
    assert created.id is not None
    updated = svc.update(created.id, WorkspaceSettingUpdate(notes="updated note"))
    assert updated.notes == "updated note"
    advanced = svc.advance_metric(created.id, 5)
    assert advanced.version_num == created.version_num + 5
    svc.transition_status(created.id, 'deprecated')
    svc.delete(created.id)
    assert len(bus.recent(10)) >= 4


def test_settings_store_service_validation_and_errors(tmp_path) -> None:
    svc, _ = _make_service(tmp_path)
    with pytest.raises(NotFoundError):
        svc.get(999)
    with pytest.raises(ValidationError):
        svc.create(WorkspaceSettingCreate(name="Bad", status="not_allowed"))
    with pytest.raises(ValidationError):
        svc.list_page(sort_by="drop_table")
    batch = svc.bulk_create(
        WorkspaceSettingBulkCreate(items=[WorkspaceSettingCreate(**{'name': 'feature.dark_mode', 'category': 'ui', 'status': 'enabled', 'version_num': 2, 'change_count': 3, 'rollout_pct': 100, 'priority': 2, 'notes': 'Default enabled'}), WorkspaceSettingCreate(**{'name': 'feature.ai_assistant', 'category': 'beta', 'status': 'beta', 'version_num': 1, 'change_count': 1, 'rollout_pct': 25, 'priority': 3, 'notes': 'Opt-in flag'})])
    )
    assert len(batch) == 2
    items, meta = svc.list_page(page=1, page_size=1)
    assert len(items) == 1
    assert meta.total_items == 2
    assert meta.has_next is True
