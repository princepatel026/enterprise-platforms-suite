"""SQLite repository integration tests for Workspace Settings."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.settings_store import WorkspaceSetting
from app.infrastructure.repositories.settings_store import SQLiteWorkspaceSettingRepository


def _make_repo(tmp_path) -> SQLiteWorkspaceSettingRepository:
    return SQLiteWorkspaceSettingRepository(DatabaseManager(tmp_path / "settings_store.db"))


def test_settings_store_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(WorkspaceSetting(**{'name': 'feature.dark_mode', 'category': 'ui', 'status': 'enabled', 'version_num': 2, 'change_count': 3, 'rollout_pct': 100, 'priority': 2, 'notes': 'Default enabled'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'feature.dark_mode'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_settings_store_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([WorkspaceSetting(**{'name': 'feature.dark_mode', 'category': 'ui', 'status': 'enabled', 'version_num': 2, 'change_count': 3, 'rollout_pct': 100, 'priority': 2, 'notes': 'Default enabled'}), WorkspaceSetting(**{'name': 'feature.ai_assistant', 'category': 'beta', 'status': 'beta', 'version_num': 1, 'change_count': 1, 'rollout_pct': 25, 'priority': 3, 'notes': 'Opt-in flag'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='enabled')
    assert len(filtered) >= 1
    searched = repo.list_items(search='featu')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
