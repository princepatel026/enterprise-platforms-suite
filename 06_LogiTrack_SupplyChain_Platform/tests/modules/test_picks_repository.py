"""SQLite repository integration tests for Pick Tasks."""
from __future__ import annotations

from app.core.database import DatabaseManager
from app.domain.models.picks import PickTask
from app.infrastructure.repositories.picks import SQLitePickTaskRepository


def _make_repo(tmp_path) -> SQLitePickTaskRepository:
    return SQLitePickTaskRepository(DatabaseManager(tmp_path / "picks.db"))


def test_picks_repo_crud(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    created = repo.create(PickTask(**{'name': 'Pick Tasks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Pick Tasks.'}))
    assert created.id == 1
    fetched = repo.get_by_id(1)
    assert fetched is not None
    assert fetched.name == 'Pick Tasks Record Alpha'
    fetched.name = "Renamed"
    repo.update(fetched)
    assert repo.get_by_id(1).name == "Renamed"
    assert repo.delete(1) is True
    assert repo.delete(1) is False
    assert repo.get_by_id(1) is None


def test_picks_repo_bulk_and_filters(tmp_path) -> None:
    repo = _make_repo(tmp_path)
    batch = repo.bulk_create([PickTask(**{'name': 'Pick Tasks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Pick Tasks.'}), PickTask(**{'name': 'Pick Tasks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Pick Tasks.'})])
    assert len(batch) == 2
    assert repo.count_items() == 2
    filtered = repo.list_items(status='active')
    assert len(filtered) >= 1
    searched = repo.list_items(search='pick ')
    assert len(searched) >= 1
    deleted = repo.bulk_delete([item.id for item in batch])
    assert deleted == 2
    assert repo.count_items() == 0
