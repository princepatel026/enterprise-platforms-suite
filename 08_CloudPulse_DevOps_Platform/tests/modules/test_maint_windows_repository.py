"""SQLite repository integration tests for Maintenance."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.maint_windows import MaintWindow
from app.infrastructure.repositories.maint_windows import SQLiteMaintWindowRepository


def _make_repo(tmp_path) -> SQLiteMaintWindowRepository:
    return SQLiteMaintWindowRepository(DatabaseManager(tmp_path / "maint_windows.db"))


def test_maint_windows_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(MaintWindow(**{'name': 'Maintenance Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Maintenance.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Maintenance Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_maint_windows_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([MaintWindow(**{'name': 'Maintenance Record Alpha', 'category': 'reliability', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Maintenance.'}), MaintWindow(**{'name': 'Maintenance Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Maintenance.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='maint')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
